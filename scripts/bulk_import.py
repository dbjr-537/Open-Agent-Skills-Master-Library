#!/usr/bin/env python3
"""Rights-aware snapshot importer for public GitHub repositories.

Only repositories whose GitHub API reports a recognized redistributable license
are copied. Upstream files and license notices are retained; no source is run.
"""
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "MASTER-CATALOG" / "bulk-import-sources.json"
DEST = ROOT / "GitHub"
REPORT_PATH = ROOT / "MASTER-CATALOG" / "LAST-BULK-IMPORT-REPORT.json"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ALLOW = {
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC",
    "MPL-2.0", "Unlicense", "CC0-1.0", "0BSD", "LGPL-2.1",
    "LGPL-3.0", "GPL-2.0", "GPL-3.0", "AGPL-3.0",
}
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "Open-Agent-Skills-Master-Library",
}
if TOKEN:
    HEADERS["Authorization"] = "Bearer " + TOKEN


def api(repo):
    request = urllib.request.Request(
        "https://api.github.com/repos/" + repo, headers=HEADERS
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    imported, skipped, failed = [], [], []
    DEST.mkdir(parents=True, exist_ok=True)

    # A small batch limits individual pushes; the next dispatch resumes at the
    # first source that does not already have importer provenance.
    batch_limit = 3
    for item in data["sources"]:
        if len(imported) >= batch_limit:
            break

        repo = item["repository"]
        folder = DEST / repo.replace("/", "--")
        if folder.exists() and (folder / "SOURCE-METADATA.json").is_file():
            skipped.append({
                "repository": repo,
                "reason": "destination already exists and has source metadata",
            })
            continue

        staging = DEST / (folder.name + ".importing")
        if folder.exists():
            shutil.rmtree(folder)
        if staging.exists():
            shutil.rmtree(staging)

        try:
            metadata = api(repo)
            license_id = (metadata.get("license") or {}).get("spdx_id") or "NOASSERTION"
            if license_id not in ALLOW:
                skipped.append({
                    "repository": repo,
                    "reason": "license not on allowlist: " + license_id,
                })
                continue

            with tempfile.TemporaryDirectory() as temp_dir:
                checkout = Path(temp_dir) / "src"
                subprocess.run(
                    [
                        "git", "clone", "--depth", "1", "--no-checkout",
                        "https://github.com/" + repo + ".git", str(checkout),
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                )
                source_commit = subprocess.check_output(
                    ["git", "-C", str(checkout), "rev-parse", "HEAD"],
                    text=True,
                ).strip()
                archive = Path(temp_dir) / "source.tar"
                subprocess.run(
                    [
                        "git", "-C", str(checkout), "archive",
                        "--format=tar", "--output", str(archive), "HEAD",
                    ],
                    check=True,
                )
                staging.mkdir(parents=True, exist_ok=True)
                with tarfile.open(archive, "r:") as source_tar:
                    source_tar.extractall(path=staging, filter="data")

            provenance = {
                "upstream": metadata.get("html_url"),
                "repository": repo,
                "source_commit": source_commit,
                "license_spdx": license_id,
                "license_name": (metadata.get("license") or {}).get("name"),
                "category": item.get("category"),
                "import_method": "shallow-clone git-archive snapshot; upstream files retained",
                "source_default_branch": metadata.get("default_branch"),
            }
            (staging / "SOURCE-METADATA.json").write_text(
                json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
            )
            os.replace(staging, folder)
            imported.append({
                "repository": repo,
                "license": license_id,
                "commit": source_commit,
            })
        except Exception as error:
            if staging.exists():
                shutil.rmtree(staging, ignore_errors=True)
            failed.append({"repository": repo, "error": str(error)})

    report = {"imported": imported, "skipped": skipped, "failed": failed}
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "imported": len(imported),
        "skipped": len(skipped),
        "failed": len(failed),
    }, indent=2))


if __name__ == "__main__":
    main()
