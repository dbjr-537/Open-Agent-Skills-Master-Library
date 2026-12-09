# Source Register

This register tracks candidate upstream projects for staged import. **A listing here does not mean the source files have been copied.** Each project must be checked for its license and import method before redistribution.

## GitHub

| Source project | Upstream | Import status | Notes |
|---|---|---|---|
| Anthropic Skills | https://github.com/anthropics/skills | Catalogued; not imported | Check repository license and file-level notices |
| OpenAI Skills | https://github.com/openai/skills | Catalogued; not imported | Check repository license and file-level notices |
| Hugging Face Skills | https://github.com/huggingface/skills | Catalogued; not imported | Check repository license and file-level notices |
| Superpowers | https://github.com/obra/superpowers | Catalogued; not imported | Check repository license and file-level notices |
| Awesome Agent Skills (VoltAgent) | https://github.com/VoltAgent/awesome-agent-skills | Catalogued; not imported | Curated index; preserve upstream attribution |
| Matt Pocock Skills | https://github.com/mattpocock/skills | Catalogued; not imported | Check repository license and file-level notices |
| Claude Scientific Skills | https://github.com/K-Dense-AI/claude-scientific-skills | Catalogued; not imported | Check repository license and file-level notices |
| SkillCorpus | https://github.com/evermind-ai/SkillCorpus | Catalogued; not imported | Check repository license and file-level notices |
| Agent Skills Corpus | https://github.com/lawrence3699/agent-skills-corpus | Catalogued; not imported | Check repository license and file-level notices |
| Awesome Skills | https://github.com/jwierzb/awesome-skills | Catalogued; not imported | Discovery index |
| Awesome AI Agent Skills | https://github.com/seb1n/awesome-ai-agent-skills | Catalogued; not imported | Discovery index |
| Agent Skills | https://github.com/aiescu/agent-skills | Catalogued; not imported | Check repository license and file-level notices |

## GitLab

| Source project | Upstream | Import status | Notes |
|---|---|---|---|
| Antigravity Awesome Skills | https://gitlab.com/flocomm/antigravity-awesome-skills | Catalogued; not imported | Advertises broad cross-agent skill support; verify current contents and license |
| SKA AI Skills | https://gitlab.com/ska-telescope/ska-ai-skills | Catalogued; not imported | Check project license and provenance |
| James Hebden Skills | https://gitlab.com/jhebden/skills | Catalogued; not imported | Check project license and provenance |
| GitLab Agentic Productivity | https://gitlab.com/gitlab-org/ai-engineering/agent-foundations/agentic-productivity | Catalogued; not imported | Check project license and provenance |
| Interweb Mozambique Agent Skills | https://gitlab.com/interweb-mz/agent-skills | Catalogued; not imported | Check project license and provenance |
| E1dred Agent Skills | https://gitlab.com/e1dred/agent-skills | Catalogued; not imported | Check project license and provenance |
| GitLab AI Skills | https://gitlab.com/gitlab-org/ai/skills | Catalogued; not imported | Check project license and provenance |

## Additional discovery sources

- https://www.officialskills.sh/
- https://gitlab.com/explore/projects/topics/skills
- https://about.gitlab.com/gitlab-duo/prompt-library/


## AI software candidate intake — December 2026

See [AI Software Candidate Intake — Research Pass 2](AI-SOFTWARE-CANDIDATES-PASS-2.md) for candidate GitHub projects, GitLab discovery leads, model-card requirements and the Bitbucket search status. These are catalogued candidates only; no source files are claimed imported.

## Import policy

1. Preserve each upstream repository as its own named folder; do not merge source trees.
2. Retain original license, copyright, NOTICE, attribution, and provenance files.
3. Import full source trees only when redistribution is permitted by the applicable license or explicit permission.
4. For repositories with no license or unclear rights, keep a source record and link; do not copy the source files.
5. Record the upstream URL, source commit/tag, import date, license, and any local changes.
6. Do not silently modify imported source content. Put local adaptations in separate files or clearly marked overlays.
7. After the bulk intake phase, inspect for duplicates, malware/supply-chain risks, compatibility, quality, and maintenance status.

## Multidisciplinary research intake — December 9, 2026

See [Earth, Magnetism, Materials, Mathematics & Aerospace — Research Pass 3](EARTH-MAGNETISM-MATERIALS-MATH-AEROSPACE-PASS-3.md) for official USGS/NOAA/NIST/Materials Project sources, mathematics learning resources, NASA aerospace research portals, preliminary GitHub leads, and the next discovery queue. These are research references and unverified candidate leads; no third-party source trees or datasets were imported in this pass.

## Botanical, biodiversity and NASA software intake — December 9, 2026

See [Botanical Data, Biodiversity APIs & NASA Software — Research Pass 4](BOTANICAL-BIODIVERSITY-NASA-SOFTWARE-PASS-4.md) for Kew POWO, GBIF occurrence/download APIs, USDA PLANTS downloads, NASA Software Catalog release controls, and preliminary GitHub leads. These are catalogued references; no third-party source trees or datasets were imported in this pass.


## AI workflow, orchestration and document intelligence candidates — December 2026

| Source project | Upstream | Import status | Notes |
|---|---|---|---|
| Haystack | https://github.com/deepset-ai/haystack | Catalogued; not imported | RAG, pipelines and agent components; verify exact license and dependencies |
| Agenta AI Agent Platforms index | https://github.com/Agenta-AI/awesome-ai-agent-platforms | Catalogued; not imported | Discovery index; check each listed project's own license |
| PaddleOCR | https://github.com/PaddlePaddle/PaddleOCR | Catalogued; not imported | OCR/document parsing; repository advertises Apache-2.0; verify model-weight terms |
| Docling | https://github.com/docling-project/docling | Catalogued; not imported | Document conversion and parsing; verify license and model assets |
| Unstructured | https://github.com/Unstructured-IO/unstructured | Catalogued; not imported | Document ingestion and partitioning; review core and optional components separately |
| Tesseract OCR | https://github.com/tesseract-ocr/tesseract | Catalogued; not imported | OCR engine; verify language-data provenance |
| OCRmyPDF | https://github.com/ocrmypdf/OCRmyPDF | Catalogued; not imported | Searchable PDF pipeline; verify dependencies |
| n8n | https://github.com/n8n-io/n8n | Catalogued; not imported | Workflow automation; Sustainable Use License, not OSI-approved open source |
| Dify | https://github.com/langgenius/dify | Catalogued; not imported | AI workflow platform; Dify Open Source License has additional conditions |
| Langflow | https://github.com/langflow-ai/langflow | Catalogued; not imported | Visual AI workflow builder; verify current release/license |
| Activepieces | https://github.com/activepieces/activepieces | Catalogued; not imported | Automation platform; distinguish MIT core from commercial features |
| Temporal | https://github.com/temporalio/temporal | Catalogued; not imported | Durable workflow orchestration |
| Apache Airflow | https://github.com/apache/airflow | Catalogued; not imported | Data workflow orchestration |
| Prefect | https://github.com/PrefectHQ/prefect | Catalogued; not imported | Python workflow orchestration; verify edition boundaries |
| LiteLLM | https://github.com/BerriAI/litellm | Catalogued; not imported | LLM gateway and model routing; review enterprise components |
| Browser Use | https://github.com/browser-use/browser-use | Catalogued; not imported | Browser agent framework; review permissions and sandboxing |

The candidates above are discovery records, not imported source trees. Confirm current repository activity, exact revision, all applicable licenses, dependency licenses, model-weight terms and redistribution rights before importing.

## Additional skill, workflow and document-intelligence sources — 2026-12-09

| Source project | Upstream | Inspection | License / rights note | Import status |
|---|---|---|---|---|
| Awesome Agent Skills | https://github.com/VoltAgent/awesome-agent-skills | README and LICENSE fetched; MIT LICENSE observed | MIT license present; check individual linked skill repositories for their own terms | Catalogued only |
| Apify Awesome Skills | https://github.com/apify/awesome-skills | README and LICENSE fetched; Apache-2.0 LICENSE observed | Check each linked skill and dependency separately | Catalogued only |
| Skill Seekers | https://github.com/yusufkaraaslan/Skill_Seekers | README and LICENSE fetched; MIT LICENSE observed | Tool can ingest docs/repos/PDFs into skill packages; generated outputs retain source rights obligations | Catalogued only |
| RAGFlow | https://github.com/ragflow/ragflow | README and LICENSE fetched; Apache-2.0 LICENSE observed | Verify bundled components, models and third-party assets | Catalogued only |
| Trigger.dev | https://github.com/triggerdotdev/trigger.dev | README and LICENSE fetched; Apache-2.0 LICENSE observed | Verify self-hosted versus managed-service boundaries | Catalogued only |
| Kestra | https://github.com/kestra-io/kestra | README and LICENSE fetched; Apache-2.0 LICENSE observed | Verify plugins and enterprise features independently | Catalogued only |
| Microsoft MarkItDown | https://github.com/microsoft/markitdown | README and LICENSE fetched; MIT LICENSE observed | README warns that it accesses resources with current process privileges; sandbox untrusted inputs | Catalogued only |
| Stirling-PDF | https://github.com/Stirling-Tools/Stirling-PDF | README and LICENSE fetched | Root license contains directory-specific exceptions/terms; inspect every directory before copying | Catalogued only |
| MinerU | https://github.com/opendatalab/MinerU | README fetched; root LICENSE path not found in inspection | Do not redistribute until applicable code/model license is located and verified | Metadata-only pending rights review |
| InternScience Awesome Scientific Skills | https://github.com/InternScience/Awesome-Scientific-Skills | LICENSE fetched; README.md at root not found | MIT LICENSE observed; inspect actual repository tree and individual skill content before import | Catalogued pending structure review |
| Awesome AI Radar | https://github.com/mmaxpo/awesome-ai-radar | Found through current web research | Discovery index only; each upstream project must be separately reviewed | Catalogued only |

Searches also surfaced Microsoft MarkItDown, PaddleOCR, Tesseract, Docling, Unstructured, Scrapling and Firecrawl as document-ingestion and web-data candidates. These are catalogued as leads; this pass did not import their source trees.

## AI agents, electromagnetics and aerospace simulation — December 9, 2026

See [AI Agent Frameworks, Electromagnetics & Aerospace Simulation — Research Pass 5](AI-AGENTS-ELECTROMAGNETICS-AEROSPACE-PASS-5.md) for agent framework candidates, Meep/openEMS/CSXCAD, OpenMagnetics discovery, RocketPy and spacecraft simulation leads. All are catalogued candidates; no third-party source trees were imported in this pass.


## Scientific AI, chemistry, biology, robotics & engineering — December 9, 2026

See [Scientific AI, Chemistry, Biology, Robotics & Engineering — Research Pass 6](SCIENTIFIC-AI-CHEMISTRY-BIOLOGY-ROBOTICS-ENGINEERING-PASS-6.md) for scientific research agents, computational chemistry, molecular simulation, bioinformatics workflows, robotics middleware/simulation, CAD/CAE, CFD, and numerical physics. License checks are mixed: some exact root licenses were fetched; others remain metadata-only pending package-level or component-level review. No third-party source trees were imported in this pass.


## Biomedical AI, neuroscience, quantum computing & robotics — December 9, 2026

See [Biomedical AI, Neuroscience, Quantum Computing & Robotics — Research Pass 7](BIOMEDICAL-AI-NEUROSCIENCE-QUANTUM-ROBOTICS-PASS-7.md) for biomedical research agents, laboratory automation, neural simulation, quantum SDKs, and robotics/biomechanics simulation. Exact license files were fetched for Biomni, ToolUniverse, PyLabRobot, Brian 2, NEST, Cirq, PennyLane and MuJoCo; other entries remain metadata-only pending further verification. No upstream source trees or datasets were imported.


## Advanced materials, protein design, medical imaging & quantum chemistry — December 9, 2026

See [Advanced Materials, Protein Design, Medical Imaging & Quantum Chemistry — Research Pass 8](ADVANCED-MATERIALS-PROTEIN-DESIGN-MEDICAL-IMAGING-QUANTUM-CHEMISTRY-PASS-8.md). Includes materials-science workflows and APIs, quantum chemistry, protein prediction/design, medical imaging, neuroimaging, and multicellular simulation. Root licenses were fetched for PySCF, AlphaFold 2/3 code, ProteinMPNN, MONAI, TorchIO and Nilearn; model weights, databases, data assets, and other components have separate terms. No source trees or datasets were imported.


## Batteries, electromagnetics, semiconductors & scientific workflows — December 9, 2026

See [Batteries, Electromagnetics, Semiconductor TCAD & Scientific Materials Workflows — Research Pass 9](BATTERIES-ELECTROMAGNETICS-SEMICONDUCTORS-SCIENTIFIC-WORKFLOWS-PASS-9.md). Includes battery modeling, multiphysics and electromagnetic solvers, semiconductor TCAD, materials-data interoperability, scientific workflow orchestration, and molecular/particle simulation. PyBaMM BSD-3-Clause, DEVSIM Apache-2.0, OPTIMADE specification CC BY 4.0, LAMMPS GPL-2.0 and Elmer's reported GPL/LGPL component terms are recorded with appropriate caveats. No third-party source trees or datasets imported.


## Nanotechnology, superconductivity, AI materials discovery & robotics simulation — December 9, 2026

See [Nanotechnology, Superconductivity, AI Materials Discovery & Robotics Simulation — Research Pass 10](NANOTECHNOLOGY-SUPERCONDUCTIVITY-AI-MATERIALS-ROBOTICS-SIMULATION-PASS-10.md). Covers atomistic simulation, materials ML and catalysis, quantum transport and superconductivity, robot simulation and robot model assets. License screening notes include ASE LGPL, GPAW GPL-3.0-or-later, pyiron_atomistics BSD-3-Clause, and per-robot-directory licensing in MuJoCo Menagerie. No third-party source trees, weights, datasets or robot assets imported.


## Speech, voice, audio and music AI candidates — December 9, 2026

| Source project / family | Upstream | Import status | Notes |
|---|---|---|---|
| OpenAI Whisper | https://github.com/openai/whisper | Catalogued; not imported | ASR; review model artifacts and use case |
| faster-whisper | https://github.com/SYSTRAN/faster-whisper | Catalogued; not imported | CTranslate2 ASR implementation; model weights separate |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | Catalogued; not imported | C/C++ inference; model artifact rights separate |
| NVIDIA NeMo | https://github.com/NVIDIA/NeMo | Catalogued; not imported | Speech toolkit; check model-by-model terms |
| Vosk | https://github.com/alphacep/vosk-api | Catalogued; not imported | Offline ASR; language model terms vary |
| sherpa-onnx | https://github.com/k2-fsa/sherpa-onnx | Catalogued; not imported | On-device audio toolkit |
| Qwen3-ASR | https://github.com/QwenLM/Qwen3-ASR | Catalogued; not imported | Verify exact model card and checkpoint terms |
| SeamlessM4T | https://github.com/facebookresearch/seamless_communication | Catalogued; not imported | Speech/text translation; release-specific terms |
| Piper | https://github.com/rhasspy/piper | Catalogued; not imported | TTS; voice model terms must be checked individually |
| Coqui TTS / XTTS | https://github.com/coqui-ai/TTS | Catalogued; not imported | TTS and voice cloning; model and consent restrictions |
| F5-TTS | https://github.com/SWivid/F5-TTS | Catalogued; not imported | Verify weights and training-data terms |
| OpenVoice | https://github.com/myshell-ai/OpenVoice | Catalogued; not imported | Voice conversion/cloning; consent safeguards |
| CosyVoice | https://github.com/FunAudioLLM/CosyVoice | Catalogued; not imported | Verify release-specific rights |
| Fish Speech | https://github.com/fishaudio/fish-speech | Catalogued; not imported | Verify current code and weight terms |
| Parler-TTS | https://github.com/huggingface/parler-tts | Catalogued; not imported | Check exact checkpoint terms |
| StyleTTS2 | https://github.com/yl4579/StyleTTS2 | Catalogued; not imported | Check pretrained assets and data rights |
| pyannote.audio | https://github.com/pyannote/pyannote-audio | Catalogued; not imported | Diarization; some pretrained models are gated or separately licensed |
| AudioCraft / MusicGen / AudioGen / MAGNeT | https://github.com/facebookresearch/audiocraft | Catalogued; not imported | Separate code, checkpoint and dataset terms |
| ACE-Step | https://github.com/ace-step/ACE-Step | Catalogued; not imported | Music generation; verify release-specific terms |
| Stable Audio Open | https://github.com/Stability-AI/stable-audio-tools | Catalogued; not imported | Community-license conditions apply; not unrestricted commercial use |
| YuE | https://github.com/multimodal-art-projection/YuE | Catalogued; not imported | Verify checkpoint and dataset rights |
| MOSS-TTS / MOSS-SoundEffect | https://github.com/EpochME/moss-tts | Catalogued; not imported | Speech and sound generation; inspect model family terms |
| AuK | https://github.com/Tencent-Hunyuan/AuK | Catalogued; not imported | Unified speech/audio generation and editing; check code and weights separately |
| Demucs | https://github.com/facebookresearch/demucs | Catalogued; not imported | Source separation; check pretrained weights |
| Ultimate Vocal Remover | https://github.com/Anjok07/ultimatevocalremovergui | Catalogued; not imported | GUI integrates third-party models with separate terms |
| DeepFilterNet | https://github.com/Rikorose/DeepFilterNet | Catalogued; not imported | Speech enhancement |
| RNNoise | https://github.com/xiph/rnnoise | Catalogued; not imported | Noise suppression |
| librosa | https://github.com/librosa/librosa | Catalogued; not imported | Audio analysis |
| Essentia | https://github.com/MTG/essentia | Catalogued; not imported | Music/audio analysis; review component license |
| Mozilla Common Voice | https://common-voice.github.io/common-voice-docs/en/datasets/ | Catalogued; not imported | Current docs state CC0 language datasets and prohibit speaker identification; confirm release terms |
| LibriSpeech / LibriTTS | https://www.openslr.org/ | Catalogued; not imported | Confirm dataset version and source rights |
| MUSDB18 | https://sigsep.github.io/datasets/musdb.html | Catalogued; not imported | Verify dataset license and commercial-use restrictions |
| Freesound | https://freesound.org/ | Catalogued; not imported | Per-recording license varies; retain attribution |

This pass created local documentation and templates only. No audio models, model weights, recordings, datasets or third-party source trees were copied.
