#!/usr/bin/env python3
"""Rights-aware snapshot importer for public GitHub repositories.

Only repositories whose GitHub API reports a recognized license are copied.
Git LFS pointer assets are recorded in SOURCE-METADATA.json and omitted from
the Git snapshot because the source LFS objects are not mirrored into this repo.
"""
import json, os, re, shutil, subprocess, tempfile, tarfile, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "MASTER-CATALOG" / "bulk-import-sources.json"
DEST = ROOT / "GitHub"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ALLOW = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MPL-2.0", "Unlicense", "CC0-1.0", "0BSD", "LGPL-2.1", "LGPL-3.0", "GPL-2.0", "GPL-3.0", "AGPL-3.0"}
HEADERS = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "Open-Agent-Skills-Master-Library"}
if TOKEN:
    HEADERS["Authorization"] = "Bearer " + TOKEN
LFS_VERSION = b"version https://git-lfs.github.com/spec/v1"
# Repositories blocked by GitHub push protection or manual security review.
# Do not bypass secret scanning to import them.
QUARANTINED_REPOS = {"huginn/huginn"}

def api(repo):
    req = urllib.request.Request("https://api.github.com/repos/" + repo, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def find_lfs_pointers(root):
    omitted = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        try:
            with path.open("rb") as handle:
                head = handle.read(1024)
            if not head.startswith(LFS_VERSION):
                continue
            text = head.decode("utf-8", errors="replace")
            oid = re.search(r"^oid sha256:([0-9a-f]{64})$", text, re.M)
            size = re.search(r"^size ([0-9]+)$", text, re.M)
            omitted.append({
                "path": path.relative_to(root).as_posix(),
                "oid_sha256": oid.group(1) if oid else None,
                "size_bytes": int(size.group(1)) if size else None,
                "reason": "Git LFS object not mirrored; pointer recorded, binary omitted"
            })
            path.unlink()
        except (OSError, UnicodeError):
            continue
    return omitted

def main():
    data = json.loads(CATALOG.read_text())
    imported, skipped, failed = [], [], []
    DEST.mkdir(parents=True, exist_ok=True)
    batch_limit = 3
    for item in data["sources"]:
        if len(imported) >= batch_limit:
            break
        repo = item["repository"]
        if repo in QUARANTINED_REPOS:
            skipped.append({"repository": repo, "reason": "quarantined: secret-scanning/push-protection review required"})
            continue
        folder = DEST / repo.replace("/", "--")
        if folder.exists() and (folder / "SOURCE-METADATA.json").is_file():
            skipped.append({"repository": repo, "reason": "already imported with source metadata"})
            continue
        staging = DEST / (folder.name + ".importing")
        if folder.exists():
            shutil.rmtree(folder)
        if staging.exists():
            shutil.rmtree(staging)
        try:
            meta = api(repo)
            license_info = meta.get("license") or {}
            license_id = license_info.get("spdx_id") or "NOASSERTION"
            if license_id not in ALLOW:
                skipped.append({"repository": repo, "reason": "license not on allowlist: " + license_id})
                continue
            with tempfile.TemporaryDirectory() as tmp:
                checkout = Path(tmp) / "src"
                subprocess.run(
                    ["git", "clone", "--depth", "1", "--no-checkout", "https://github.com/" + repo + ".git", str(checkout)],
                    check=True, stdout=subprocess.DEVNULL
                )
                revision = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
                archive = Path(tmp) / "source.tar"
                subprocess.run(["git", "-C", str(checkout), "archive", "--format=tar", "--output", str(archive), "HEAD"], check=True)
                staging.mkdir(parents=True, exist_ok=True)
                with tarfile.open(archive, "r:") as source_tar:
                    source_tar.extractall(path=staging, filter="data")
            omitted_lfs = find_lfs_pointers(staging)
            provenance = {
                "upstream": meta.get("html_url"),
                "repository": repo,
                "source_commit": revision,
                "license_spdx": license_id,
                "license_name": license_info.get("name"),
                "category": item.get("category"),
                "import_method": "shallow-clone git-archive snapshot; upstream text and source files retained",
                "source_default_branch": meta.get("default_branch"),
                "omitted_lfs_assets": omitted_lfs,
                "omitted_lfs_asset_count": len(omitted_lfs)
            }
            (staging / "SOURCE-METADATA.json").write_text(json.dumps(provenance, indent=2) + "\n")
            os.replace(staging, folder)
            imported.append({"repository": repo, "license": license_id, "commit": revision, "omitted_lfs_assets": len(omitted_lfs)})
        except Exception as error:
            if staging.exists():
                shutil.rmtree(staging, ignore_errors=True)
            failed.append({"repository": repo, "error": str(error)})
    report = {"imported": imported, "skipped": skipped, "failed": failed}
    (ROOT / "MASTER-CATALOG" / "LAST-BULK-IMPORT-REPORT.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"imported": len(imported), "skipped": len(skipped), "failed": len(failed)}, indent=2))

if __name__ == "__main__":
    main()
