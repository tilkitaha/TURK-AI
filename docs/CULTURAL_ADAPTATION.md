# Cultural adaptation research design

Hypothesis: explicit, revocable preferences improve perceived response appropriateness without changing semantic correctness.

## Data contract
Opt-in session profile: locale, optional self-selected broad region, tone and detail. Region may suggest locale, but is not evidence of ethnicity, religion, dialect or personality. Explicit preferences override regional defaults. No GPS, contact lists, private messages, demographic inference or covert profiling. No profile persistence in this version. The profile is not sent to the LLM provider.

## Architecture
Command understanding remains independent of response rendering. The renderer adapts formatting and register only after intent and slots are validated. The profile is data, not a prompt instruction. No device execution is claimed.

## Next experiment
Recruit consenting native speakers across varied Turkish-speaking communities, including diaspora. Ask each to choose preferred response style; compare generic vs personalized responses in randomized blinded pairs. Measure semantic preservation, preference win rate, politeness and subgroup error rates, with uncertainty intervals. Do not infer preference from a region alone. Test counterfactual region swaps with identical explicit preferences, and evaluate regional vocabulary with independently annotated examples.

Future work: user-confirmed glossary aliases, dialect-aware parsing, optional local preference storage with deletion, and a multilingual benchmark. These are not implemented. No claim of improved user satisfaction until measured.
