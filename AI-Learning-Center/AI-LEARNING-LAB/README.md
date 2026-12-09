# AI Learning Lab

A hands-on, original-code companion to the AI Learning Center. Projects are designed to run locally on a CPU first, then be extended to use GPUs or hosted model APIs.

## Learning paths

1. **Beginner — Python foundations:** variables, functions, files, JSON, errors, tests.
2. **Intermediate — machine learning:** train and evaluate a small classifier; understand data leakage and metrics.
3. **Advanced — mini language model:** tokenize text, build a tiny causal transformer, train on a small text corpus, and sample output.
4. **Agents — tool use:** build a constrained agent that selects from an allowlisted set of local tools.
5. **Bots — messaging adapters:** start from safe Telegram/Discord skeletons with secrets in environment variables.

## Quick start

Use Python 3.11 or newer.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python beginner/python/lesson_01.py
python intermediate/ml/train_classifier.py
python agents/tool_agent.py
```

For the mini-LLM, install the optional PyTorch dependency separately for your platform:
```bash
pip install torch
python advanced/mini-llm/train.py --steps 300
```

## Project map

- `beginner/python/` — short exercises with expected outcomes
- `intermediate/ml/` — reproducible small-model training and evaluation
- `advanced/mini-llm/` — educational character-level causal transformer
- `agents/` — tool-using agent with strict tool allowlisting
- `bots/` — messaging bot starter templates
- `cheat-sheets/` — concise original reference sheets
- `tests/` — lightweight tests for the safe local agent

## Important limits and safety

- The mini-LLM is a teaching example, not a production LLM and not comparable to commercial frontier models.
- Agent tools are local, explicitly allowlisted functions. Never pass arbitrary shell commands or unrestricted filesystem access to a model.
- Put API tokens in environment variables or a secret manager. Never commit credentials, personal data, or production data.
- Bot templates intentionally do not include live tokens or automatic message-sending behavior.
- Dependencies have their own licenses. Review package and model terms before commercial deployment.
- Training data must be lawfully obtained and appropriate for the intended use.

## Suggested milestones

- [ ] Finish all beginner exercises.
- [ ] Train and evaluate the baseline classifier.
- [ ] Train the mini-LLM and inspect generated text.
- [ ] Add a new read-only local tool to the agent and write a test.
- [ ] Choose one bot platform and complete its official setup.
- [ ] Add logging, rate limits, authorization, and human approval before any real-world action.

See the parent [AI Learning Center](../README.md) for books, courses, notebooks, official documentation, and video lessons.
