# Technical learning guide
1. Unicode: explain NFC and Turkish I/İ; add tests for IŞIK and decomposed characters.
2. Rules: explain fullmatch vs search, named groups, integer bounds and why negation needs context. Add support for '07:30 için alarm ayarla' using tests first.
3. ML: character n-grams, TF-IDF, logistic regression and abstention. Collect independent train/dev/test examples; tune only on dev.
4. LLM: system prompts, few-shot examples, JSON schema, tokenization, transformer attention and hallucination. Schema compliance is not semantic correctness. Test invented times and malicious instructions.
5. Localization: translation transfers meaning; localization adapts conventions, terminology, politeness, placeholders and formats. Turkish is agglutinative with vowel harmony; the current regex covers only selected forms. Build a bilingual glossary and review ten UI messages with a native speaker.
6. Evaluation: accuracy, macro F1, exact match, confusion matrices and data leakage. Explain why passing unit tests does not mean high model accuracy.
7. Demo: compare 'Saat 07:30 alarm kur', 'Wi-Fi açma' and '25:90 alarm kur'. Explain weaknesses and next steps. Disclose AI-assisted development and describe only your own actual contributions.
