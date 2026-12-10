#!/usr/bin/env python3
"""Rights-aware snapshot importer for public GitHub repositories.

Only repositories whose GitHub API reports a recognized, redistributable license
are copied. Source history is recorded in SOURCE-METADATA.json; upstream files,
including their own license/NOTICE files, are preserved. No source code is run.
"""
import json, os, shutil, subprocess, tempfile, urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CATALOG=ROOT/"MASTER-CATALOG"/"bulk-import-sources.json"
DEST=ROOT/"GitHub"
TOKEN=os.environ.get("GITHUB_TOKEN","")
ALLOW={"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","ISC","MPL-2.0","Unlicense","CC0-1.0","0BSD","LGPL-2.1","LGPL-3.0","GPL-2.0","GPL-3.0","AGPL-3.0"}
HEADERS={"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"Open-Agent-Skills-Master-Library"}
if TOKEN: HEADERS["Authorization"]="Bearer "+TOKEN

def api(repo):
    req=urllib.request.Request("https://api.github.com/repos/"+repo,headers=HEADERS)
    with urllib.request.urlopen(req,timeout=30) as r: return json.load(r)

def main():
    data=json.loads(CATALOG.read_text())
    imported=[]; skipped=[]; failed=[]
    DEST.mkdir(parents=True,exist_ok=True)
    batch_limit=3  # Keep each GitHub push comfortably below the 2 GiB push ceiling.\n    for item in data["sources"]:\n        if len(imported) >= batch_limit:\n            break\n        repo=item["repository"]
        folder=DEST/(repo.replace("/","--"))
        # A prior interrupted copy can leave a directory without provenance.
        # Only treat a folder as complete when the importer wrote its metadata.
        if folder.exists() and (folder/"SOURCE-METADATA.json").is_file():
            skipped.append({"repository":repo,"reason":"destination already exists and has source metadata"})
            continue
        staging=DEST/(folder.name+".importing")
        if folder.exists():
            shutil.rmtree(folder)
        if staging.exists():
            shutil.rmtree(staging)
        try:
            meta=api(repo)
            lic=(meta.get("license") or {}).get("spdx_id") or "NOASSERTION"
            if lic not in ALLOW:
                skipped.append({"repository":repo,"reason":"license not on allowlist: "+lic})
                continue
            with tempfile.TemporaryDirectory() as tmp:
                checkout=Path(tmp)/"src"
                subprocess.run(["git","clone","--depth","1","--no-checkout","https://github.com/"+repo+".git",str(checkout)],check=True,stdout=subprocess.DEVNULL)
                rev=subprocess.check_output(["git","-C",str(checkout),"rev-parse","HEAD"],text=True).strip()
                # Export the committed tree directly instead of copying a mutable
                # checkout; this avoids transient missing-file errors in large repos.
                archive=Path(tmp)/"source.tar"
                subprocess.run(["git","-C",str(checkout),"archive","--format=tar","--output",str(archive),"HEAD"],check=True)
                import tarfile
                staging.mkdir(parents=True,exist_ok=True)
                with tarfile.open(archive,"r:") as tf:
                    tf.extractall(path=staging,filter="data")
            provenance={"upstream":meta.get("html_url"),"repository":repo,"source_commit":rev,"license_spdx":lic,"license_name":(meta.get("license") or {}).get("name"),"category":item.get("category"),"import_method":"shallow-clone git-archive snapshot; upstream files retained","source_default_branch":meta.get("default_branch")}
            (staging/"SOURCE-METADATA.json").write_text(json.dumps(provenance,indent=2)+chr(10))
            os.replace(staging,folder)
            imported.append({"repository":repo,"license":lic,"commit":rev})
        except Exception as e:
            if staging.exists():
                shutil.rmtree(staging,ignore_errors=True)
            failed.append({"repository":repo,"error":str(e)})
    report={"imported":imported,"skipped":skipped,"failed":failed}
    (ROOT/"MASTER-CATALOG"/"LAST-BULK-IMPORT-REPORT.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"imported":len(imported),"skipped":len(skipped),"failed":len(failed)},indent=2))
    # Per-repository failures are recorded in the report; keep the batch green so
    # the report and successful snapshots are committed for review.

if __name__=="__main__": main()
