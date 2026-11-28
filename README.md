# TÜRK-AI — Turkish Language Intelligence Engine

Independent educational research prototype for Turkish device commands. Not affiliated with Samsung. No device actions. Developed with AI assistance for hands-on study and verification.

## Architecture
Turkish Unicode normalization → conservative ambiguity guard → deterministic regex rules → optional LLM fallback → structured output validation. A separate supervised character TF-IDF + logistic regression baseline enables comparison.

## Run locally
```sh
python -m venv .venv
# Activate the environment for your OS
pip install -r requirements.txt
python -m unittest discover -s tests -v
python evaluate.py
streamlit run app.py
```

Optional provider: set OPENAI_API_KEY and TURKAI_MODEL to a compatible model. Never commit secrets. The optional hybrid button can send command text to the provider.

## Initial local benchmark
38 authored synthetic training examples and 29 test examples.

| Baseline | Intent accuracy | Macro F1 |
|---|---:|---:|
| Rules | 51.7% | 48.1% |
| ML | 27.6% | 7.2% |

The local implementation passed 11 unit tests. These are preliminary results, not production accuracy; the tiny dataset contains near variants and the ML threshold is not calibrated. Remote CI, live API and UI results are not yet verified.

## Learning sequence
See [study guide](docs/STUDY.md) for exercises. Next milestones: independent native-speaker dataset with train/dev/test splits, broader Turkish morphology, bilingual localization and placeholder checks, model comparison and error analysis. Current scope is command understanding, not full localization. Keyword guards are not a complete security or negation solution.

## Cultural intelligence experiment
The consent-first response layer supports explicit Turkish/US English/UK English locale, tone and response length. Optional broad region suggests a locale but never determines personality, ethnicity or dialect. Preferences do not modify intent or extracted slots and are not passed to the LLM. Eight additional offline tests have been authored; remote execution is not yet verified. See [research protocol](docs/CULTURAL_ADAPTATION.md). Regional vocabulary learning and persistent preference history remain future work.

## Regional demo
Run `streamlit run app.py` and choose a self-described variety and a colloquial example. Confirm the proposed normalization to compare semantic results. The interface also includes a synthetic coverage benchmark and research protocol. Run `python evaluate_regional.py` to reproduce the coverage comparison. This is a dictionary-based integration demonstration, not a trained regional classifier. Nine integration tests have been authored; execution and browser deployment are not yet verified.
