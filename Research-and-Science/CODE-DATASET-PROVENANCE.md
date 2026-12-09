# Code Dataset Provenance and Rights Checklist

A code dataset can contain source code, documentation, issue discussions, metadata, generated examples, and derived artifacts with different rights and privacy implications. Dataset availability does not by itself grant permission to reuse every record.

## Major discovery sources

| Dataset / project | Upstream | What it offers | Provenance / rights caution |
|---|---|---|---|
| The Stack / BigCode | https://www.bigcode-project.org/docs/about/the-stack/ | Large code corpus with repository and license metadata | Records retain original repository license obligations; inspect dataset version, terms, attribution and opt-out/removal policy |
| The Stack v2 | https://huggingface.co/bigcode | Updated code corpus and associated metadata | Review current dataset card, split-specific terms, and source license mapping |
| CodeSearchNet | https://github.com/github/CodeSearchNet | Code-search pairs across programming languages | Review dataset license, source attribution and benchmark terms |
| BigCodeBench | https://github.com/bigcode-project/bigcodebench | Practical code-generation benchmark tasks | Check benchmark license, task provenance and execution safety |
| HumanEval | https://github.com/openai/human-eval | Function-level code-generation evaluation | Check repository license and execute generated code in isolation |
| MBPP | https://github.com/google-research/google-research/tree/master/mbpp | Mostly basic Python programming problems | Check dataset-specific license and benchmark use terms |
| LiveCodeBench | https://github.com/LiveCodeBench/LiveCodeBench | Time-aware coding benchmark with recent problems | Check source problem rights, release splits and evaluation rules |
| SWE-bench | https://github.com/SWE-bench/SWE-bench | Real repository issue-resolution tasks | Task repositories retain their own licenses; inspect task artifacts and benchmark terms |
| CommitPack / code commit datasets | https://huggingface.co/datasets | Searchable dataset discovery lead | Do not ingest without dataset-card and source-provenance review |

## Mandatory dataset record

- Dataset name and canonical source:
- Dataset card / documentation URL:
- Exact revision, version, or snapshot:
- Download date:
- Maintainer:
- Dataset license / terms:
- Underlying source-code licenses:
- Provenance fields retained:
- Repository / commit / file identifiers retained:
- Attribution obligations:
- Personal data / secrets / credentials screening:
- Opt-out and deletion mechanism:
- Known malicious or vulnerable code handling:
- Redistribution permission:
- Commercial training / fine-tuning permission:
- Evaluation-only restrictions:
- Storage location and access controls:
- Transformations, filtering and deduplication:
- Dataset hash / manifest:
- Approval owner and review date:

## Intake controls

1. Prefer datasets with explicit dataset cards, provenance, and source-license metadata.
2. Separate permissively licensed code from weak-copyleft, copyleft, custom-licensed, and unknown-license records.
3. Preserve repository URL, commit, file path, license identifier and attribution where provided.
4. Never strip license headers or attribution during normalization.
5. Remove secrets, access tokens, private keys, personal data, and sensitive information before internal use.
6. Maintain opt-out/removal processing and refresh from current approved dataset versions.
7. Keep evaluation datasets separate from training data to reduce contamination.
8. Scan code and archives before executing; run all benchmark code in disposable, network-restricted sandboxes.
9. Record synthetic data separately from human-authored source code and document the generation model and terms.
10. Get legal review for ambiguous rights, commercial fine-tuning, redistribution, and cross-border data processing.

## BigCode Stack note

BigCode describes The Stack as source code gathered from repositories with varying licenses and emphasizes retaining original license obligations and provenance. Its documentation describes versions and removal/opt-out handling. Therefore, “permissively licensed dataset” is not a blanket license for every record: the version, per-record provenance and applicable source terms remain important.

Reference: https://www.bigcode-project.org/docs/about/the-stack/
