# Data card v0.3

Purpose: demonstrate regional vocabulary lookup, Turkish command normalization and personalization without inferring a user's geographic origin. Not a production speech or dialect dataset.

## Lexicon
77 entries across eight broad sampling categories. 24 short source-supported gloss records with links to local cultural or municipal documentation; 53 illustrative unverified candidates. Multiple entries for a form are allowed where meanings or local records differ. No origin label is exclusive. Native review is pending for every record. Source links document factual glosses; they do not grant permission to copy full dictionaries. Candidate records are AI-assisted examples, not observations from speakers.

Fields: id, form, gloss, region, place, source, provenance, review, exclusive.

## Commands
113 normalized-unique synthetic utterances after removing 24 punctuation duplicates. 82 train, 11 dev, 20 test. Family groups are confined to a single split. Six intent labels include abstention. Alarm slots are hour and minute. Templates and semantic overlap across splits remain possible; not independent human data. No user logs or recordings were collected.

Fields: id, text, intent, slots, split, family, provenance.

## Evaluation
Standard rules, extended rules, and character n-gram cosine nearest-neighbor classifier. Threshold selected on dev. The extended rule grammar was authored with awareness of synthetic command patterns. The test score is a controlled coverage demonstration, not evidence of generalization to dialects. No regional origin classifier is trained.

## Next stage
Recruit native speakers with informed consent, independently annotate glosses and intents with two reviewers, resolve disagreements, record speaker-independent splits, measure inter-annotator agreement and per-region confidence intervals, add truly unseen paraphrases. Treat mixed varieties as valid and avoid stereotypes. Do not collect location, ethnicity or other sensitive information merely for classification.
