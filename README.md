# TÜRK-AI | Regional Turkish Language Intelligence

**[Live research demo](https://turk-ai-language-lab.vercel.app)** · [Interview walkthrough](docs/INTERVIEW_DEMO.md) · [Data card](docs/DATA_CARD_V2.md)

An independent, AI-assisted educational prototype exploring dialect-to-standard written Turkish normalization and consent-based cultural adaptation. Not affiliated with Samsung. Regional varieties are legitimate forms of Turkish, not errors; normalization targets a particular register.

## v1.0 — Presentation-ready research prototype

```text
Regional utterance
  → Unicode-aware tokenization and protected spans
  → Explicit dictionary + learned parallel mappings
  → Optional induced suffix transformation
  → Candidate standard written Turkish + edit trace + ambiguity warnings
  → Optional consent-based response style and local correction export
```

### Try the demo
- **Nörüyon gardaş?** → Ne yapıyorsun kardeş?
- **Odayı temizliyom.** → Odayı temizliyorum. (learned hybrid)
- **Denizde yüzüyom.** → Denizde yüzüyorum. (experimental productive mode)
- **Duşta çimdim.** → context cue and review warning rather than a forced translation.
- **07:30'da gidiyom.** → 07:30'da gidiyorum.

No API key or network inference. The browser learns a compact statistical transducer from 874 synthetic training pairs. It uses 108 learned lexical mappings and three induced progressive suffix rules. Experimental productive rules are disabled by default. The cultural response layer supports a small set of dialogue intents, not open-ended conversation. Text and preferences are not uploaded by the application.

### Reproducible evidence
1,108 parallel sentences: 874 train / 108 dev / 126 test. 157 explicit normalization records and 77 regional glossary entries. All parallel sentences are synthetic, with overlapping lexical families between the main splits; no human speech or independent annotations.

| Method | Synthetic exact match |
|---|---:|
| Dictionary | 93/126 (73.8%) |
| Learned hybrid | 123/126 (97.6%) |
| Productive hybrid (experimental) | 125/126 (99.2%) |

13/13 normalization regression checks executed successfully. A separate synthetic lexical-family ablation holds out 10 verb families (30 test examples): dictionary 0/30, learned hybrid 0/30, productive mode 30/30. The latter is evidence of productive suffix-pattern coverage only, not general dialect understanding. Full errors are in [the evaluation report](data/normalization_report_v4.json). The remaining main-test error **arayacam → arayacağım** is deliberately retained.

### Run locally
```bash
git clone https://github.com/tilkitaha/TURK-AI.git
cd TURK-AI
python -m http.server 8000
# Open http://localhost:8000/demo/
```
Use Node.js to reproduce the model checks:
```bash
node demo/test_engine.cjs
node demo/test_normalization.cjs
```
Canonical corpus: `data/parallel_v4.json`; generator: `demo/build_parallel.cjs`. The browser snapshots are versioned alongside their source JSON.

### Neural research extension (not executed)
```bash
pip install -r training/requirements.txt
python training/train_byt5.py --epochs 2
```
The optional ByT5 script requires downloading pretrained weights and adequate compute. No Transformer checkpoint, live API, or neural performance is claimed. The public demo is a trained statistical/rule hybrid. Independent speaker-disjoint parallel data, human semantic-preservation judgments, more context disambiguation, and production validation remain required.

### Deployment verification
Production Vercel deployment reports READY; the live v1.0 HTML returned HTTP 200. Six scripted smoke checks against a minimal simulated DOM passed (initial render, benchmark, free text, engine mode, ambiguity and cultural response). This is not a real browser end-to-end test. The execution environment could not resolve the public hostname directly; Vercel's authenticated fetch verified the response.

### Project history
The earlier command-understanding laboratory is retained under the secondary research section. It is not the central dialect normalization task.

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

## Browser research laboratory v0.3
Open `demo/index.html` after cloning the repository, or run `python -m http.server 8000` from the repository root and visit http://localhost:8000/demo/. No API key, external scripts or package installation required. The browser uses its own JS rule engine and a supervised character n-gram cosine nearest-neighbor baseline; it does not call the Python or LLM pipeline.

- `data/lexicon_v2.json`: 77 records, 24 documented glosses with source links, 53 illustrative candidates awaiting review. Regions are sampling categories, not speaker-origin predictions.
- `data/commands_v2.json`: 113 unique normalized synthetic commands (82 training, 11 development, 20 test). 24 duplicate normalized rows were removed. No human recordings or representative samples.
- `data/report_v2.json`: executed browser-engine benchmark; 14/14 regression checks passed. Standard rules 13/20, extended rules 20/20, nearest-neighbor 17/20. The threshold 0.55 was selected on dev. Extended rules were authored with knowledge of the synthetic patterns, so the 100% coverage is not a generalization claim. No browser end-to-end test or live hosting verified yet.
- `demo/data.js` bundles the JSON snapshots; regenerate after dataset changes using the script below.

Research background: [TDK Ağız Araştırmaları](https://agiz.tdk.gov.tr/) and [Karahan's three-group classification](https://agiz.tdk.gov.tr/tdk_arsiv_pdf/TDKAAd4c35112-72f1-4c15-929a-a934ac05f754.pdf). Independent speaker-disjoint validation remains required. The lexical glosses are short factual paraphrases; source publication does not imply a bulk redistribution license. No full source dictionary copied.

Reproduce browser engine tests: `node demo/test_engine.cjs`. Rebuild browser data: `python demo/rebuild_data.py`. See [dataset card](docs/DATA_CARD_V2.md). Production Vercel deployment reports READY. [Open the live browser demo](https://turk-ai-language-lab.vercel.app). External browser interaction has not yet been independently verified.

## v0.4 — Regional Turkish to standard written Turkish
The browser opens on sentence normalization rather than device commands. The engine applies longest matching explicit phrase and token mappings without recursively rewriting output. It preserves punctuation, numbers and unmatched text; potentially ambiguous lexical forms are flagged rather than automatically converted. 157 normalization records include authored and generated candidates awaiting native-speaker review. 20/20 synthetic development examples matched their expected output in an executed JavaScript check. This is not evidence of independent dialect translation accuracy. Unknown forms may remain unchanged; no neural translation or general semantic understanding is claimed. Standard written Turkish is the target register, not a claim that regional varieties are incorrect. Device-command tools remain available under the secondary research panel.

Data: `data/normalization_v3.json`, `data/normalization_checks.json`. Engine: `demo/standardize.js`. Browser snapshot: `demo/normalization_data.js`. Next step: independently annotated parallel sentences, context-sensitive ambiguity resolution, speaker-disjoint evaluation (exact match, chrF, semantic preservation), and an optional model-based fallback.
