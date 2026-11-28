# Turkish regional language research

Eight engineering categories: Istanbul/standard, Marmara/Thrace, Aegean/Western Anatolia, Mediterranean, Central Anatolia, Black Sea, Eastern Anatolia, Southeastern Anatolia. These are sampling strata, not a validated linguistic taxonomy. Istanbul standard is a reference register, not the only Istanbul variety. Regional dialects overlap and vary substantially within provinces.

Illustrative forms for annotation: Ege: geliyom, gari; İç Anadolu: nörüyon, hele; Karadeniz: geliyrum, uşağum; Doğu Anadolu: geliyem, gedirem; Güneydoğu: hele, shared local forms; Marmara/Trakya: be ya; Akdeniz: shared colloquial forms; Istanbul reference: geliyorum, ne yapıyorsun. These examples are not exclusive or verified regional labels. Do not infer origin or identity from them.

## Research design
Collect consented, native-speaker annotated utterances; record self-described language variety optionally, separate speaker IDs across train/dev/test, include unknown/mixed labels, annotate intent and negation. Compare character n-grams and multilingual transformer embeddings against a standard Turkish baseline. Measure per-region macro F1, slot exact match, abstention and semantic preservation. Keep user-chosen response style independent of inferred dialect. No automatic dialect imitation or geographic inference.

Current implementation: taxonomy, illustrative glossary, exact user-confirmed alias normalization. No trained dialect recognizer, audio recognition or regional performance results.
