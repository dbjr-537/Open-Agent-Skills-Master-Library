# Audio Dataset Provenance and Rights Checklist

Audio datasets often contain copyrighted recordings, identifiable voices, personal information, music performances, transcripts and metadata. A public download link is not a blanket grant of training, redistribution or commercial-use rights.

## Dataset discovery register

| Dataset / collection | Official source | Purpose | Initial rights note |
|---|---|---|---|
| Mozilla Common Voice | https://common-voice.github.io/common-voice-docs/en/datasets/ | Multilingual speech recognition and speech research | Current documentation says datasets are CC0; users must not attempt to identify speakers. Download through Mozilla Data Collective from Common Voice 23.0 onward |
| LibriSpeech | https://www.openslr.org/12 | Read English speech recognition | Confirm the exact release terms and underlying audiobook/source rights before redistribution or commercial use |
| LibriTTS / LibriTTS-R | https://www.openslr.org/60 | TTS and speaker modeling | Verify release-specific license, speaker consent and source audio terms |
| TED-LIUM | https://www.openslr.org/ | Speech recognition and alignment | Verify source TED talk terms and dataset release conditions |
| VoxForge | http://www.voxforge.org/ | Speech recognition | Check current download terms and each language pack |
| MUSDB18 | https://sigsep.github.io/datasets/musdb.html | Music source separation | Check dataset license and commercial-use restrictions |
| FSD50K | https://github.com/sonyc-project/弱 | Environmental sound event detection | Confirm canonical dataset URL and license; review source recordings |
| AudioSet | https://research.google.com/audioset/ | General audio event classification | Dataset metadata and linked media have distinct access and rights restrictions |
| Freesound | https://freesound.org/ | Sound effects and field recordings | Every recording has an individual license; preserve creator attribution and terms |
| MusicCaps | https://github.com/google-research/google-research/tree/master/music_caps | Music captioning | Review annotations, source music links and use restrictions |
| Clotho | https://zenodo.org/record/4783391 | Audio captioning | Verify exact Zenodo record and license before use |

## Required dataset intake record

- Dataset name, canonical URL and maintainer:
- Exact version, release, split and download date:
- Dataset card / documentation snapshot:
- License and terms URL:
- Underlying recording/source licenses:
- Performer / speaker consent basis:
- Personal data and re-identification risks:
- Redistribution permission:
- Commercial training and fine-tuning permission:
- Evaluation-only or research-only restrictions:
- Attribution and notice requirements:
- Speaker identification restrictions:
- Removal / opt-out process:
- Retention and deletion schedule:
- Filtering, transformations and deduplication:
- Hash manifest and storage location:
- Approval owner and review date:

## Required controls

1. Keep raw recordings separate from derived clips, transcripts, embeddings and speaker labels.
2. Do not infer a speaker's identity from voice recordings or attempt re-identification where prohibited.
3. Remove accidental secrets and personal information from transcripts and metadata.
4. Respect consent, withdrawal, deletion and dataset-specific opt-out mechanisms.
5. Keep train, validation and evaluation splits separate; document speaker leakage controls.
6. Avoid using copyrighted commercial music for training unless the rights basis is documented.
7. Preserve per-file license and attribution data when the dataset contains mixed licenses.
8. Use sandboxed processing for untrusted media; enforce duration, size, codec and decompression limits.
9. Record the exact preprocessing and segmentation pipeline.
10. Obtain legal review for commercial model training or redistribution when rights are unclear.

## Common Voice note

Mozilla's current documentation says Common Voice datasets are now distributed through Mozilla Data Collective and identifies CC0 licensing for its language datasets. It also states that users must not attempt to determine speaker identities. Re-check the specific release's terms and download agreement at intake.
