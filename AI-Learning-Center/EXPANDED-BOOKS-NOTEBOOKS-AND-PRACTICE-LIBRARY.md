# AI Learning Center — Expanded Books, Notebooks and Practice Library

Research expansion: 2026-12-08. This is a curated index of books, notebooks, exercises, cheat sheets and short lessons.

**Rights rule:** Free to read is not the same as permission to redistribute. Link to official books and course pages. Mirror code only after checking the exact LICENSE, NOTICE, bundled assets, datasets and dependencies. Non-commercial material is not suitable for commercial redistribution without permission.

## 1. Free-to-read books and open textbooks

| Resource | What to learn | Access and rights note |
|---|---|---|
| [Dive into Deep Learning](https://d2l.ai/) | Python, deep learning, attention, transformers | Free interactive textbook; check its license before mirroring text/assets. |
| [The Little Book of Deep Learning](https://fleuret.org/public/lbdl.pdf) | Neural networks and optimization | Free author-hosted PDF; verify rights notice before redistribution. |
| [Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/) | Backpropagation and neural networks | Free to read; do not assume public-domain status. |
| [Deep Learning](https://www.deeplearningbook.org/) | Deep learning foundations | Official free online edition; link rather than mirror absent permission. |
| [Understanding Deep Learning](https://udlbook.github.io/udlbook/) | Modern deep learning and transformers | Free online book; check current text/figure license. |
| [Mathematics for Machine Learning](https://mml-book.github.io/) | Linear algebra, calculus, probability, optimization | Free official resources; check edition license. |
| [An Introduction to Statistical Learning](https://www.statlearning.com/) | Statistical learning with R and Python | Official free editions and labs; check redistribution terms. |
| [Think Python](https://allendowney.github.io/ThinkPython/) | Python fundamentals | Free online book; preserve stated open-license terms. |
| [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) | Practical Python automation | Free to read online; this does not authorize copying the whole book. |
| [Pro Git](https://git-scm.com/book/en/v2) | Git and collaboration | Free online book under Creative Commons terms; retain attribution/license. |
| [The Hitchhiker's Guide to Python](https://docs.python-guide.org/) | Python tooling and best practices | Free online; check repository/site license before mirroring. |
| [Python Tutorial](https://docs.python.org/3/tutorial/) | Python language and standard library | Official documentation; preserve documentation notices. |

Useful book indexes: [Free Programming Books: AI](https://github.com/Ralpberry-Labs/free-programming-books-ai), [Awesome Free AI Books](https://github.com/MarcosSete/awesome-free-ai-books), and [Free Programming Books: Python](https://github.com/Ralpberry-Labs/free-programming-books-python). They are indexes, not blanket permission to redistribute the linked books. The AI index says it links official free editions and the Python index distinguishes open-license books from free-to-read, all-rights-reserved books.

## 2. Build LLMs from scratch

| Project | Practical content | Rights / access note |
|---|---|---|
| [LLMs-from-scratch by Sebastian Raschka](https://github.com/rasbt/LLMs-from-scratch) | Tokenization, embeddings, attention, GPT architecture, pretraining and fine-tuning | Companion code for the book; check LICENSE and preserve attribution. |
| [nanoGPT](https://github.com/karpathy/nanoGPT) | Compact GPT training and fine-tuning | Educational codebase; verify current license and maintenance status. |
| [minGPT](https://github.com/karpathy/minGPT) | Minimal GPT implementation | Educational codebase; review upstream license. |
| [micrograd](https://github.com/karpathy/micrograd) | Autograd and neural-network fundamentals | Small implementation for understanding gradients. |
| [llm.c](https://github.com/karpathy/llm.c) | GPT-2 training in C/CUDA | Advanced; requires compatible hardware and toolchain. |
| [LLM From Scratch Lab](https://github.com/lerabyte/llm-from-scratch) | Seven guided missions to build a GPT-style model | Project states MIT; verify LICENSE at import time. |
| [LLMs from Scratch — Assem Sabry](https://github.com/assemsabry/LLMs-from-scratch) | Theory and practical model pipeline | Check exact license and maturity before mirroring. |
| [Modern LLM Notebook](https://github.com/walkinglabs/modern-llm-notebook) | BPE, data cleaning, pretraining, SFT, MoE, inference, quantization, evaluation | Project states CC BY-NC-SA 4.0; non-commercial restriction. Catalog/link only for commercial use. |
| [LLM Notebook](https://github.com/dummJo/LLM-Notebook) | 26 notebooks: tokenizer, attention, MoE, training, RLHF, inference and evaluation | Project states CC BY-NC-SA 4.0; non-commercial restriction. |
| [GPT from Scratch](https://github.com/kevinpdev/gpt-from-scratch) | Single-notebook GPT training walkthrough | Check exact license before any mirror. |
| [Build Your Own AI](https://github.com/kuroko1t/build-your-own-ai) | Tutorials for LLMs, GPT, OCR, translation, robotics and more | Curated links; each linked project has its own terms. |

Suggested learning order: character-level language model → tokenizer/BPE → embeddings → positional information → self-attention → transformer blocks → training loop → validation → sampling → instruction fine-tuning → evaluation → inference optimization.

## 3. Build AI agents and bots

| Project | What it teaches | Rights / access note |
|---|---|---|
| [Microsoft AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | 18 lessons, code, videos, agent patterns, tools, RAG and trust | Official course; some cloud examples need an account/subscription. |
| [A Tour of Agents](https://github.com/ahumblenerd/tour-of-agents) | Plain-Python agent, tool calls, loop, state, memory and guardrails | Browser-based course; inspect terms before copying. |
| [Building Agents](https://github.com/adrianchira/building-agents) | Weekly build: agent loop, tools/permissions, context and harness | Project states MIT; API use may incur provider costs. |
| [Build AI Agents](https://github.com/panteamkhh/build-ai-agents) | Five-phase agent playbook, exercises, solutions and offline capstone | Project states MIT; verify upstream license before import. |
| [Build Your Own AI Agent](https://github.com/Lay4U/build-your-own-ai-agent) | 12 projects: tool schemas, embeddings, state machines, RAG and multi-agent | Project states MIT; hosted API or local Ollama. |
| [GenAI Agents](https://github.com/NirDiamant/GenAI_Agents) | 64 tutorials from single bots to multi-agent systems | Custom non-commercial license reported; catalog-only unless terms permit. |
| [AI Agents Course](https://github.com/ezponda/ai-agents-course) | Python, RAG, coding agents, PydanticAI, MCP and evaluations | Check exact license and provider requirements. |
| [Hugging Face Agents Course](https://huggingface.co/learn/agents-course) | Agent fundamentals, tools, frameworks and deployment | Free course; linked materials retain their own terms. |
| [OpenAI Agents SDK for Python](https://openai.github.io/openai-agents-python/) | Orchestration, tools, handoffs, guardrails and tracing | Official docs; API usage may incur costs. |

### Messaging bot frameworks
- [python-telegram-bot](https://docs.python-telegram-bot.org/) — Telegram commands, handlers, async updates and webhooks.
- [aiogram](https://docs.aiogram.dev/) — asynchronous Telegram bots.
- [discord.py](https://discordpy.readthedocs.io/) — Discord bots and integrations.
- [Slack Bolt for Python](https://slack.dev/bolt-python/) — Slack apps, events, commands and middleware.
- [Rasa](https://rasa.com/docs/) — conversational assistants and dialogue systems.

Every bot should implement authentication, command permissions, rate limits, safe input handling, secret management, audit logs and stop/timeout rules.

## 4. Full AI engineering curricula
- [Zero to AI](https://github.com/PavanMudigonda/zero-to-ai) — project describes 950+ notebooks covering Python, math, ML, deep learning, LLMs, RAG, agents, fine-tuning, MLOps, evaluation and safety. It is evolving; check phase maturity and exact license.
- [AI Engineering: From Foundations to Production Agents](https://github.com/nexageapps/AI) — project states MIT; CPU-first notebooks from ML to RAG, agents and deployment.
- [Python for AI/ML](https://github.com/timothy-watt/python-for-ai-ml) — book-style curriculum with Colab notebooks, Python and data-science foundations.
- [ML-Course](https://github.com/ML-course/master) — Python, Jupyter and OpenML course; project states CC0 for its materials, while linked books retain their own rights.
- [fast.ai Practical Deep Learning](https://course.fast.ai/) — code-first deep learning.
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/) — build and operate AI products.
- [Stanford CS336: Language Modeling from Scratch](https://stanford-cs336.github.io/) — advanced language-model implementation and systems course.

## 5. Cheat sheets and quick references

Official references:
- [Python language reference](https://docs.python.org/3/reference/) and [standard library](https://docs.python.org/3/library/).
- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html) and [pandas guide](https://pandas.pydata.org/docs/user_guide/index.html).
- [PyTorch tutorials](https://pytorch.org/tutorials/) and [API reference](https://pytorch.org/docs/stable/index.html).
- [Transformers](https://huggingface.co/docs/transformers/index), [PEFT](https://huggingface.co/docs/peft/index) and [TRL](https://huggingface.co/docs/trl/index).
- [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html), [GitHub Skills](https://skills.github.com/) and [OpenAI Cookbook](https://cookbook.openai.com/).

Original quick-reference sheets to develop in this center (write original examples; do not copy proprietary cheat sheets):
1. Python for AI: venv, pip, imports, types, exceptions, pathlib, async/await, logging and tests.
2. NumPy/pandas: arrays, dataframes, missing data, plotting and train/test splits.
3. PyTorch: tensors, shapes, devices, autograd, modules, optimizers, dataloaders and checkpoints.
4. Transformer anatomy: tokens, embeddings, Q/K/V, attention, MLP, normalization and residuals.
5. LLM training: datasets, tokenization, batches, loss, optimizers, validation and checkpoints.
6. Fine-tuning: SFT, LoRA, QLoRA, PEFT, DPO, data hygiene and overfitting checks.
7. Inference: temperature, top-k/top-p, KV cache, batching, quantization, latency and throughput.
8. RAG: parsing, chunking, embeddings, vector search, reranking, citations and evaluation.
9. Agents: tool schemas, control loop, state, memory, retries, idempotency, approvals and stop conditions.
10. MCP/APIs: transports, tools, resources, auth, schema validation, timeouts and error handling.
11. Bots: webhook vs polling, commands, sessions, permissions, rate limits and platform review.
12. Security: prompt injection, untrusted content, secret isolation, sandboxing, least privilege and retention.
13. Debugging: reproducible seeds, structured logs, traces, minimal test cases and regression suites.
14. Deployment: Docker, environment variables, health checks, monitoring, quotas, rollback and backups.

## 6. Short videos and bite-sized lessons
- [Karpathy: Zero to Hero](https://karpathy.ai/zero-to-hero.html) — neural networks from first principles.
- [3Blue1Brown: Neural Networks](https://www.3blue1brown.com/topics/neural-networks) — visual mathematical intuition.
- [StatQuest](https://statquest.org/) — statistics, ML and neural-network explainers.
- [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/) — focused lessons on LLM apps, agents, RAG and evaluation.
- [Hugging Face YouTube](https://www.youtube.com/@HuggingFace) — models and tooling tutorials.
- [freeCodeCamp](https://www.youtube.com/@freecodecamp) — coding tutorials and project courses.

## 7. Ten hands-on milestones

| Stage | Build | Completion test |
|---|---|---|
| Python | CLI utility reads structured data and writes a report | Tests pass; errors handled; no secrets committed. |
| ML | Train a scikit-learn classifier | Report baseline, test metrics and failure cases. |
| Neural nets | Train a small PyTorch network | Explain tensor shapes, loss and gradients. |
| Mini LLM | Train tiny GPT on permitted small corpus | Show training and separate validation loss. |
| Fine-tuning | Tune a permitted small model/dataset | Compare base vs tuned results and document licenses. |
| Chatbot | Local or API-backed chat interface | Structured outputs, error handling and rate limits. |
| RAG bot | Answer from a small document set | Answers cite source passages; test retrieval failures. |
| Tool agent | Calculator and safe file-reading tools | Allowlist, argument validation, timeouts and logs. |
| Messaging bot | Telegram/Discord test bot | Permission checks, abuse limits and secret protection. |
| Production agent | Monitoring, evaluations and human approvals | Regression suite, audit trail and safe stop behavior. |

## 8. Import and maintenance checklist
For every resource, record canonical URL, owner, exact revision/edition, date checked, license identifier and license file, commercial-use rights, modification/redistribution rights, third-party assets/data terms, attribution obligations, runtime/GPU requirements, API costs, test status and limitations.

Mirror only material whose exact terms allow redistribution. For free-to-read copyrighted books, keep official links and metadata, not a local copy. For NC materials, do not use commercially or redistribute beyond the license. For unknown licenses, keep catalog-only status until permission is confirmed. Never include API keys, .env files, private datasets or model weights with unclear terms.

## Research references
- [Free Programming Books: AI](https://github.com/Ralpberry-Labs/free-programming-books-ai)
- [Awesome Free AI Books](https://github.com/MarcosSete/awesome-free-ai-books)
- [Free Programming Books: Python](https://github.com/Ralpberry-Labs/free-programming-books-python)
- [Build Your Own AI](https://github.com/kuroko1t/build-your-own-ai)
- [GitHub LLM-from-scratch topic](https://github.com/topics/llm-from-scratch)

This is a discovery catalog, not a claim that every listed resource has been imported. Recheck links, versions, licenses and provider terms before mirroring or production use.