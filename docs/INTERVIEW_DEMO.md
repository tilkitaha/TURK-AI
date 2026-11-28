# Samsung interview — independent prototype walkthrough

This is an AI-assisted educational portfolio prototype, not an official Samsung product. Describe your own contribution accurately: the cultural and regional language adaptation concept, the design decisions you have personally reviewed, and the experiments you can independently reproduce.

## 90-second introduction
I wanted to investigate how a multilingual device assistant could understand regional Turkish and normalize it to standard written Turkish while preserving meaning. Instead of treating dialect as incorrect, I separate the input variety from the target register. The baseline is an explainable dictionary. The second approach learns word mappings from parallel sentences and the experimental third approach induces progressive suffix transformations. Context-sensitive ambiguity is surfaced rather than silently resolved. Personalization is explicitly opt-in and does not change the normalized meaning.

## Live demonstration (3–4 minutes)
1. Nörüyon gardaş? → Ne yapıyorsun kardeş? Show the trace.
2. Odayı temizliyom. → Odayı temizliyorum. Switch dictionary vs hybrid; the latter learned a mapping from the synthetic training set.
3. Denizde yüzüyom. → Denizde yüzüyorum. Switch to experimental productive mode; explain why it is off by default.
4. Duşta çimdim. Show context cue and abstention; do not claim disambiguation is solved.
5. Saat 07:30'da gidiyom. Show preservation of time, punctuation and person.
6. Explain the benchmark: 93/126 dictionary, 123/126 learned hybrid, 125/126 experimental. The final failure arayacam is deliberately visible. These are synthetic frames with overlapping lexical families, not a representative dialect test.
7. Show the opt-in response style and local correction export. No private data collection.

## Likely questions
- Why not just an LLM? Explain deterministic reproducibility, audit trail, latency, privacy, and limited coverage.
- Why use parallel data? It gives source/target supervision; alignment yields mappings; it is not evidence of independent speaker diversity.
- What is the risk of productive rules? Overgeneralization; unknown tokens, names, ambiguity. Keep it opt-in.
- How would you evaluate the next version? Independent speaker and lexical-family splits, chrF and human semantic-preservation judgments, negative controls, demographic fairness without inferring identity.
- How would you use a Transformer? Fine-tune a byte-level seq2seq model (ByT5) on independently annotated parallel data; validate entities, polarity and uncertain predictions. Training recipe exists but no pretrained checkpoint was trained or deployed in this release.
- What did you personally do? Be precise about your own idea, review, coding and experiments; disclose AI-assisted development. Never claim that a generated prototype is solely your work.
