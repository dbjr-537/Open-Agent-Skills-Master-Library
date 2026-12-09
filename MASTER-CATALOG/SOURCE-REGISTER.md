# Source Register

This register tracks candidate upstream projects for staged import. **A listing here does not mean the source files have been copied.** Each project must be checked for its license and import method before redistribution.

## GitHub

| Source project | Upstream | Import status | Notes |
|---|---|---|---|
| Anthropic Skills | https://github.com/anthropics/skills | Catalogued; not imported | Check repository license and file-level notices |
| OpenAI Skills | https://github.com/openai/skills | Catalogued; not imported | Check repository license and file-level notices |
| Hugging Face Skills | https://github.com/huggingface/skills | Catalogued; not imported | Check repository license and file-level notices |
| Superpowers | https://github.com/obra/superpowers | Catalogued; not imported | Check repository license and file-level notices |
| Awesome Agent Skills (VoltAgent) | https://github.com/VoltAgent/awesome-agent-skills | Catalogued; not imported | Curated index; preserve attribution |
| Claude Scientific Skills | https://github.com/K-Dense-AI/claude-scientific-skills | Catalogued; not imported | Check repository license and file-level notices |
| Haystack | https://github.com/deepset-ai/haystack | Catalogued; not imported | RAG and agent components |
| PaddleOCR | https://github.com/PaddlePaddle/PaddleOCR | Catalogued; not imported | Review code and model asset terms separately |
| Docling | https://github.com/docling-project/docling | Catalogued; not imported | Review models and dependencies |
| n8n | https://github.com/n8n-io/n8n | Catalogued; not imported | Sustainable Use License; not OSI-approved open source |
| Dify | https://github.com/langgenius/dify | Catalogued; not imported | Additional license conditions |
| LiteLLM | https://github.com/BerriAI/litellm | Catalogued; not imported | Review enterprise components |

## GitLab

| Source project | Upstream | Import status | Notes |
|---|---|---|---|
| Antigravity Awesome Skills | https://gitlab.com/flocomm/antigravity-awesome-skills | Catalogued; not imported | Verify current contents and license |
| SKA AI Skills | https://gitlab.com/ska-telescope/ska-ai-skills | Catalogued; not imported | Check project license and provenance |
| GitLab AI Skills | https://gitlab.com/gitlab-org/ai/skills | Catalogued; not imported | Check project license and provenance |

## AI video generation and production candidates — December 9, 2026

| Source project | Upstream | Import status | Rights / review note |
|---|---|---|---|
| Wan video models | https://github.com/Wan-Video/Wan2.2 | Catalogued; not imported | Review exact model-card and checkpoint terms; code/weights/data may differ |
| LTX-Video | https://github.com/Lightricks/LTX-Video | Catalogued; not imported | Repository lists Apache-2.0; verify each checkpoint |
| HunyuanVideo | https://github.com/Tencent-Hunyuan/HunyuanVideo | Catalogued; not imported | Tencent community license; not presumed unrestricted |
| Mochi | https://github.com/genmoai/mochi | Catalogued; not imported | Apache-2.0 repository listing; inspect weights and datasets |
| Open-Sora | https://github.com/hpcaitech/Open-Sora | Catalogued; not imported | Apache-2.0 repository listing; inspect assets |
| CogVideo | https://github.com/THUDM/CogVideo | Catalogued; not imported | Verify exact release and model terms |
| FastVideo | https://github.com/hao-ai-lab/fastvideo | Catalogued; not imported | Apache-2.0 repository listing; checkpoints have separate terms |
| ComfyUI | https://github.com/comfyanonymous/ComfyUI | Catalogued; not imported | Check custom nodes and model assets independently |
| Diffusers | https://github.com/huggingface/diffusers | Catalogued; not imported | Check integrated model licenses separately |
| Blender | https://github.com/blender/blender | Catalogued; not imported | GPL; add-ons and content assets separate |
| Kdenlive | https://github.com/KDE/kdenlive | Catalogued; not imported | GPL; codec/plugin terms separate |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | Catalogued; not imported | Build configuration determines LGPL/GPL obligations |
| LivePortrait | https://github.com/KwaiVGI/LivePortrait | Catalogued; not imported | Review pretrained weights and identity-consent controls |
| MuseTalk | https://github.com/TMElyralab/MuseTalk | Catalogued; not imported | Verify code and model terms separately |
| MediaPipe | https://github.com/google-ai-edge/mediapipe | Catalogued; not imported | Review model assets and bundled components |
| MMPose | https://github.com/open-mmlab/mmpose | Catalogued; not imported | Review checkpoints and datasets separately |

## Research dataset candidates

Kinetics, Something-Something, UCF101, HMDB51, ActivityNet, DAVIS, YouTube-VOS, MOTChallenge, BDD100K, nuScenes and HD-VILA-100M are catalogued in [VIDEO-DATASET-PROVENANCE.md](VIDEO-DATASET-PROVENANCE.md). Dataset access, source-video rights, consent and redistribution terms remain separate checks. No dataset files are imported.

## Import policy

1. Preserve each upstream repository as its own named folder; do not merge source trees.
2. Retain original license, copyright, NOTICE, attribution and provenance files.
3. Import full source trees only when redistribution is permitted by the applicable license or explicit permission.
4. For repositories with no license or unclear rights, keep a source record and link; do not copy source files.
5. Record upstream URL, source commit/tag, import date, license and local changes.
6. Do not silently modify imported source content. Put local adaptations in separate files or clearly marked overlays.
7. Review duplicates, malware/supply-chain risks, compatibility, quality and maintenance before deployment.

## Status note

The AI video expansion added original catalogs, a local pipeline template and an evaluation runbook. No upstream source trees, model weights, datasets, footage, voices or other media assets were copied in this pass.
