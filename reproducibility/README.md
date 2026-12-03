# Reproducing the supplementary generation

The accepted study used one first output per target and authoring strategy. The 2 December 2026 extension independently repeats each of seven AI targets three times for each of the two original strategies: 42 new requests. These examples have no expert or model quality ratings and do not change the original study.

## Published material

- `../prompt-protocol.json`: exact original system prompts, baseline instruction, schemas and model settings, with anonymised input templates.
- `../repeated-generation-data.json`: English publication records for all 42 outputs, with model labels, target labels and protocol. English question and answer fields are preserved unchanged. Chinese learning-outcome labels and `translation_zh` are omitted; workflow output text is an explicitly labelled projection, not a complete raw API response. Baseline English text remains verbatim. Complete first responses are retained locally. No quality filtering.
- `../preliminary-review.json`: Codex's preliminary inspection notes, distinguished from formal expert ratings.
- `repeated_generation_20261202.py`: standard-library-only Python runner, requiring explicit `--execute`; no calls on import or startup.

## Local inputs required

To replay the exact requests, supply the original privately held source workspace (or your own equivalent, with appropriate rights), containing:

```
SOURCE_WORKSPACE/
  experiments/best7_20261028/frozen_inputs.json
  calls/best7_20261028_Q01/request.json ... Q07/request.json
  experiments/minimal_target_only_20261029/calls/Q01/request.json ... Q07/request.json
```

The frozen inputs contain the seven confirmed outcomes. Each saved request contains the exact messages, model settings and, for the workflow, response schema and selected course passages. Original request SHA-256 values are in the published protocol. The current repository does not redistribute those full teaching passages, so the public prompts and output archive alone are not an exact input-complete replication package.

Set `OPENAI_API_KEY` or `STE_API_KEY` in your local environment. Never store a key in a request file or commit it. `OPENAI_BASE_URL` optionally changes the provider endpoint; the recorded run used `api.openai.com`. Requests may incur API charges. Review your provider pricing before execution.

```
python repeated_generation_20261202.py --source-workspace PATH_TO_SOURCE_WORKSPACE --output NEW_OUTPUT_FOLDER
python repeated_generation_20261202.py --source-workspace PATH_TO_SOURCE_WORKSPACE --output NEW_OUTPUT_FOLDER --execute
```

The first command freezes the 42-position plan without sending requests. The second executes it. Maximum 42 attempts, no retries; provider failure stops unstarted requests. A first probe is followed by at most three concurrent requests. A pre-existing request is never regenerated automatically, even if it failed. All responses and failures are preserved locally. The runner does not submit any item to expert or model evaluation. Structural validity is not a guarantee of pedagogical quality or answer uniqueness.

Settings match the original saved requests: `gpt-6.1-sol`, reasoning effort `low`, maximum 4,000 completion tokens, `store=false`. Each call asks for exactly one item; the model does not see the other repetitions. The alias is not a dated snapshot, so the same identifier cannot establish backend equivalence with the October run.

## Recorded usage

The new run returned 42 distinct response IDs, using 117,549 prompt tokens and 29,276 completion tokens (146,825 total). At the checked standard prices of US$2/million input and US$10/million output, the uncached estimate is US$0.527858. This is not a verified bill; account-specific charges and caching may differ. Response IDs and full request logs are retained privately to prevent copied-log double counting.

## Boundaries of this release

The original 28 question records, answer keys, dataset version, review form and stored-rating schema are unchanged. No identifiable reviewer files, private item-to-method mapping, raw course documents or credentials are included. The discrepancy case uses arbitrary reviewer labels and paraphrases the limited comments already discussed in the paper; it does not infer missing reasons.

Original software under `../code/` is now available under its MIT License, including a portable authoring/baseline entry point. This licence does not grant rights to generated question content, third-party teaching material or private expert records. The full original workbench remains a separate local release candidate.
