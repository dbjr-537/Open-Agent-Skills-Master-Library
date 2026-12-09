# Multidisciplinary Knowledge Library Taxonomy

This taxonomy extends the source-preserving library beyond agent skills. It defines research domains, subdomains, and intake expectations. A taxonomy entry is not evidence that content has been imported.

## 01 — Artificial Intelligence and Software
- Foundation models: open-weight, open-source, proprietary, multimodal, domain-specific.
- Local AI: CPU/GPU inference, quantization, GGUF, runtimes, serving, privacy and offline operation.
- LLMs: pretraining, fine-tuning, adapters, tokenizers, context, evaluation and deployment.
- Agents and bots: single-agent, multi-agent, coding, research, browser/computer-use, robotics, conversational.
- Frameworks and orchestration: Python, JavaScript/TypeScript, Rust, Go, Java, C/C++, notebooks and SDKs.
- GenAI: text, image, video, audio, speech, 3D and multimodal generation.
- Data and retrieval: datasets, synthetic data, RAG, vector stores, knowledge graphs, search and indexing.
- Developer assets: code templates, boilerplates, examples, APIs, MCP servers, workflows, pipelines and CI/CD.
- Operations: evaluation, observability, safety, security, governance, deployment and cost controls.
- Learning: books, courses, documentation, tutorials, cheatsheets, exercises and reproducible labs.

## 02 — Earth, Environment and Geoscience
- Geology, geophysics, mineralogy, soils, hydrology, oceans and cryosphere.
- Atmosphere, meteorology, climate, hazards, earthquakes, volcanology and environmental change.
- Remote sensing, GIS, cartography, satellite imagery, geospatial APIs and field datasets.
- Ecology, biodiversity, conservation, agriculture, forests and natural resources.
- Earth observation models, simulation software, data pipelines and research reports.

## 03 — Physics, Chemistry, Elements and Materials
- Periodic elements, isotopes, atomic and molecular structure, chemical properties and reaction data.
- Inorganic, organic, analytical, physical and computational chemistry.
- Materials science, metallurgy, polymers, ceramics, composites, nanomaterials and characterization.
- Classical and modern physics, thermodynamics, optics, acoustics, fluid mechanics and quantum science.
- Magnetism and electromagnetism: fields, flux, materials, sensors, spectroscopy, motors, generators and measured frequency response.
- Motion, dynamics, vibration, resonance, control systems and instrumentation.
- Every proposed energy or propulsion claim must be checked against conservation laws, measured data and reproducible experiments.

## 04 — Biology, Botany and Herbal Research
- Botany, taxonomy, plant ecology, ethnobotany and plant identification.
- Phytochemistry, active constituents, extraction methods and analytical chemistry.
- Traditional-use records, pharmacology, toxicology, interactions, contraindications and clinical evidence.
- Human biology, physiology, genetics, microbiology and neuroscience.
- Clearly separate traditional use, laboratory evidence, animal evidence, clinical evidence and established medical guidance. Never treat a plant name as proof of safety or efficacy.

## 05 — Human Behavior, Psychology and Communication
- Psychology, psychiatry, neuroscience, cognition, learning, memory and social behavior.
- Nonverbal communication, posture, gesture, prosody, facial action and expression research.
- Microexpression research and Facial Action Coding System (FACS) references.
- Deception, credibility assessment, misinformation, persuasion and influence.
- Forensic psychology, coercive control, manipulation, abuse prevention and psychological safety.
- Do not present body language or microexpressions as reliable lie detectors; record limitations, context, base rates and replication quality. Use behavioral research for understanding and protection, not coercion or exploitation.

## 06 — Law, Government and Public Policy
- U.S. federal, state, local, tribal and territorial law; international and comparative law.
- Statutes, regulations, administrative decisions, court opinions, dockets, treaties and legislative history.
- Business law, contracts, employment, privacy, consumer protection, IP, data governance and compliance.
- Public records, government datasets, legal APIs and document-processing tools.
- Label jurisdiction and effective date; distinguish primary authority from commentary and secondary mirrors. This library is research support, not legal advice.

## 07 — Business, Economics and Organizations
- Entrepreneurship, business formation, operations, strategy, marketing and sales.
- Accounting, finance, economics, markets, labor, supply chains and procurement.
- Management, organizational behavior, project management and productivity.
- Business datasets, public filings, government statistics, templates and software.

## 08 — Religion, Philosophy, History and Culture
- Comparative religion, theology, scriptures, traditions, institutions and historical context.
- Philosophy, ethics, logic, epistemology, metaphysics and philosophy of science.
- Primary texts, translations, commentaries, archaeology, oral histories and cultural archives.
- Present traditions fairly and distinguish primary sources, scholarly interpretation, devotional claims and contested historical claims.

## 09 — Truth, Evidence and Information Integrity
- Scientific method, evidence evaluation, causal inference and reproducibility.
- Logic, fallacies, source criticism, provenance, fact-checking and information literacy.
- Misinformation, disinformation, propaganda, rumor dynamics and media literacy.
- Track claim, evidence, counterevidence, uncertainty, date and source quality; do not label disputed claims as settled facts.

## 10 — Mathematics, Statistics and Computing Foundations
- Arithmetic, algebra, geometry, trigonometry, calculus, linear algebra and differential equations.
- Probability, statistics, optimization, numerical methods, discrete mathematics and graph theory.
- Logic, set theory, proofs, cryptography, information theory and mathematical physics.
- Open textbooks, lecture notes, problem sets, theorem libraries, datasets and mathematical software.

## 11 — Engineering, Manufacturing and Robotics
- Mechanical, electrical, electronic, civil, chemical, aerospace and systems engineering.
- CAD, CAE, simulation, control, embedded systems, sensors, actuators and robotics.
- Materials, manufacturing, metrology, reliability, test procedures, standards and safety.
- Preserve units, assumptions, revision history, test evidence and applicable standards.

## 12 — Space, Astronomy and Aerospace
- Spacecraft, satellites, avionics, structures, thermal control, power, communications and guidance/navigation/control.
- Launch vehicles, propulsion, rocket engines, combustion, fuels, feed systems and test reports.
- Astrophysics, planetary science, heliophysics, astronomy and mission science.
- NASA technical reports, mission datasets, open-source software, CAD/blueprints where rights permit, and research papers.
- Separate conceptual designs from validated engineering and flight-qualified hardware.

## 13 — Community, Education and Open Knowledge
- Open-source communities, standards bodies, research groups and developer forums.
- Open textbooks, courses, public libraries, archives, theses and dissertations.
- Community datasets, benchmarks, shared tools, working groups and technical standards.

## Intake metadata required for every item
- Title, project/repository name, owner/author and stable upstream URL.
- Source platform and source type (code, model, dataset, paper, book, API, report, template).
- Description, domain tags, programming language, runtime/hardware requirements and dependencies.
- License/terms, commercial-use status, redistribution status, attribution and access restrictions.
- Version/commit/DOI, publication or release date, last-checked date and maintenance status.
- Import status: Discovered, Catalogued, Rights checked, Imported, Reviewed.
- Evidence quality, limitations, safety/security notes and reviewer comments.

## Preservation and quality rules
1. Keep each upstream project in its own folder; preserve original structure and notices.
2. Never mirror a repository, model, book or dataset unless its license/terms permit it or permission is obtained.
3. When redistribution is unclear, store metadata and a link only.
4. Do not assume an open-weight model is OSI open source or commercially unrestricted.
5. Record model-card terms, dataset provenance, consent/privacy restrictions and benchmark limitations.
6. Scan code and dependencies for malware, secrets, unsafe install scripts and supply-chain risks before execution.
7. Keep unreviewed material quarantined; never execute downloaded code as part of cataloguing.
8. Recheck links, releases, licenses and maintenance status on a scheduled basis.
