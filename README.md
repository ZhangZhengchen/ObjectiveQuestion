# ObjectiveQuestion

**Learning outcomes and concept relations for LLM-assisted objective question authoring.**

[Project website](https://zhangzhengchen.github.io/ObjectiveQuestion/) · [Original questions](https://zhangzhengchen.github.io/ObjectiveQuestion/questions.html) · [Prompts](https://zhangzhengchen.github.io/ObjectiveQuestion/prompts.html) · [Code](code/README.md)

Research materials accompanying the accepted STE short paper:

> LLM-Assisted Objective Question Authoring for an Introductory AI Course: Guided by Learning Outcomes and Concept Relations

## What is public

- **Runnable code:** a portable generation entry point for the workflow and direct outcome-guided baseline, with original structural conversion/validation functions. Code under `code/` is MIT-licensed.
- **Original examples:** all 28 study items, shared outcomes, answer keys and the evaluation rubric. Original records and dataset version are preserved.
- **Both prompting strategies:** full workflow instructions, the literal baseline message, model settings, response schemas and evaluation prompts in [prompt-protocol.json](prompt-protocol.json).
- **Research evidence:** aggregate three-expert results, a rating-disagreement case, interpretation limits and 21 references in the [supplement](https://zhangzhengchen.github.io/ObjectiveQuestion/supplement.html).
- **Additional examples:** [42 post-acceptance first outputs](https://zhangzhengchen.github.io/ObjectiveQuestion/repeated-generation.html), comprising seven AI outcomes × two strategies × three independent requests. These are unrated and separate from the original study.

Public pages and downloads use English. English item/answer fields are unchanged; Chinese review translations are omitted from the public projection. Complete original responses and the Chinese reading edition remain local.

## Try the code

Python 3.10 or later; standard library only. From the repository root:

```sh
python code/generate.py --input code/examples/tacos-input.json --method both --output runs/preview --dry-run
```

This exports both request bodies without model calls. The input is illustrative English material, not the original frozen study input. See the [code guide](code/README.md) for opt-in API execution, input requirements, saved outputs and reproduction boundaries. Live generation requires your own supported account and may incur charges.

## Method and baseline

Teachers confirm course-grounded outcomes and concept relations. One comprehensive generation prompt implements five design checkpoints: review the outcome, analyse concept relations, draft a scenario, bound the item focus, and construct/review an objective item. Multiple response structures elicit different evidence. These are not five separately executed agents.

The baseline receives the same confirmed outcome and one literal user message:

```text
Assessment target: [outcome]

Please generate one objective question for this assessment target.
```

It receives no system instruction, source passages, concept relations or schema. The comparison concerns complete strategies; input, prompt, focus and format differences prevent component-level causal attribution. This is not claimed to be the strongest available baseline.

## Original evaluation

Two courses × seven shared outcomes × two strategies = 28 original questions. Three experts supplied 84 item reviews and 252 dimension ratings. Workflow/baseline design-quality means were 4.48/3.71 in the AI course and 4.33/3.67 in the team course (1–5). These descriptive results have small samples and low absolute inter-rater agreement. Student difficulty, discrimination and learning gains were not measured.

The additional 42 examples do not alter these sample sizes or results. Structural checks do not establish answer uniqueness or pedagogical effectiveness.

## Repository map

| Location | Contents |
|---|---|
| `index.html`, `site.css`, `site.js`, `site-data.js` | Research homepage, original-item demo, prompt comparison and descriptive results |
| `code/` | Generation/baseline runner, validators, illustrative input and MIT licence |
| `downloads/objectivequestion-code.zip` | Packaged code and exact prompt protocol |
| `questions.html`, `questions-data.json` | Original gallery and reference keys |
| `prompts.html`, `prompt-protocol.json` | Full prompts, settings and schemas |
| `supplement.html` | Evidence, disagreement case, limitations and references |
| `repeated-generation.html`, `repeated-generation-data.json` | Additional English output projections, no quality filtering |
| `preliminary-review.json` | Codex observations, not expert ratings |
| `expert-review.html`, `expert-review.js`, `expert-data.json` | Archived masked review interface, browser-local saving and JSON export |
| `reproducibility/` | Bounded repetition runner and exact-input requirements |

## Reproduction and data boundaries

The original dataset remains `oq-blind28-3374dd5b8c75`. The review interface moved to `expert-review.html`; its dataset, rating schema, storage keys and JavaScript are unchanged. Browser progress uses the same site origin. Ratings are not uploaded automatically; reviewers must export their own files. The original anonymous reviewer mirror remains frozen.

The portable runner reconstructs the original AI request bodies when supplied their frozen payloads. Private teaching documents, identifiable expert exports and the private item-to-method mapping are excluded. The original schema includes a Chinese review-translation field; public output projections omit translated content. The full legacy authoring workbench is not part of this portable code release.

## Licensing

Original software under **`code/`** is released under the [MIT License](code/LICENSE). This does not grant redistribution rights to question datasets, third-party teaching texts, expert records, or content outside `code/`. No blanket content licence is asserted.
