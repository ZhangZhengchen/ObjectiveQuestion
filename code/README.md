# Authoring and baseline code

This is a portable release of the request construction and structural checking used for the AI-course authoring comparison. It exposes both strategies through one command and reads the exact published prompt/settings/schema record in `../prompt-protocol.json`.

The method uses one comprehensive authoring prompt after teacher confirmation of outcomes and concept relations. The five pedagogical checkpoints are design decisions within that prompt, not five separate model calls. This release does not claim a novel multi-agent architecture.

## Run without an API call

Python 3.10 or later; standard library only. From the repository root:

```sh
python code/generate.py --input code/examples/tacos-input.json --method both --output runs/preview --dry-run
```

Inspect the two exported request files. The sample is illustrative English teaching material, not a replacement for the original study's private source passages. Before using your own inputs, review the learning outcome, source support and concept relations.

## Generate with your own account

Configure `OPENAI_API_KEY` or `STE_API_KEY` in the environment. Optional `OPENAI_BASE_URL` changes the endpoint. Never put a credential in source, input JSON or a Git commit.

```sh
python code/generate.py --input code/examples/tacos-input.json --method both --output runs/first-attempt --execute
```

This makes at most two potentially billable calls, one per method. `--method baseline` or `--method workflow` makes one call. There are no automatic retries, regeneration loops or model-scoring calls. Existing requests are never overwritten; choose a fresh output directory. A provider error stops unstarted methods. Opening the static website does not call a model.

The recorded settings remain `gpt-6.1-sol`, low reasoning effort, maximum 4,000 completion tokens and `store=false`. Your account must support that model and endpoint; availability is not guaranteed. A model alias does not establish an unchanged backend snapshot. Check your provider's current pricing before execution.

## What each strategy receives

| Input | Workflow | Direct outcome-guided baseline |
|---|---|---|
| Confirmed learning outcome | Yes | Same outcome |
| Course passages | Yes | No |
| Concept relations | Yes | No |
| Detailed authoring specification | Yes | No |
| Structured response schema | Yes | No |
| Fixed response format | No | No |

The baseline's sole message is exactly:

```text
Assessment target: [outcome]

Please generate one objective question for this assessment target.
```

This is a complete-strategy comparison. Input, prompt, focus and response-format differences prevent isolated causal attribution to concept relations. The baseline is intentionally minimal and is not presented as the strongest possible prompting approach.

## Output and checks

Each attempt preserves `request.json`, `response.json`, `output.txt` and recorded usage, or a failure record. Workflow structural checks validate typed answer domains and scoring contracts using the original conversion/validation functions. They do not establish answer uniqueness, pedagogical validity, learner difficulty or discrimination. Baseline free text is preserved without silently converting it to a supported format.

The original generation schema includes a Chinese review-translation field. It is retained in the exact protocol and raw local API response for reproducibility. The public examples are an English projection with that translation omitted. New outputs produced by the runner are local files until you explicitly share them.

## Reproduction boundary

The public release includes original questions, keys, prompt records, generation code, validators, the static review interface and post-acceptance examples. The complete original authoring workbench, private course-source files and identifiable expert exports are not included. The original course passages are needed for an input-complete replay; running the illustrative input is a new example, not a rerun of the published experiment.

The offline release check compares request bodies against all seven original AI workflow requests and seven baseline requests. It also applies the released validator to the 21 additional workflow outputs. These checks do not make further API calls or supply new educational evaluation evidence.

## Licence

Original software under `code/` is available under the [MIT License](LICENSE). This code licence does not grant redistribution rights to third-party course texts, question datasets, expert records or material outside `code/`. The archived prompts and questions are supplied for inspection; do not infer a blanket content licence from the software licence.
