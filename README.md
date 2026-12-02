# Objective-question authoring: study and supplementary examples

- [Research supplement](https://zhangzhengchen.github.io/ObjectiveQuestion/supplement.html): original aggregate results, a concrete rating-disagreement case, interpretation limits and all 21 references.
- [Three outputs per outcome](https://zhangzhengchen.github.io/ObjectiveQuestion/repeated-generation.html): 42 new post-acceptance first outputs, separate from the original study. Includes preliminary qualitative observations, not new expert scores.
- [Reproduction guide](reproducibility/README.md): bounded runner, exact-input requirements and release boundaries.

Public pages and supplementary downloads use English. The English question and answer fields are unchanged; Chinese review translations are omitted from the public output projection. Complete original responses and the Chinese reading edition are retained locally.

Main case: introductory AI course. Supplement: team-development course. Each course has seven shared targets and one item per target from each of two authoring approaches: 28 questions total.

- index.html: neutral-ID expert review, three dimensions, four reviewer IDs, browser-local save and JSON export.
- questions.html: targets/questions/reference keys and global prompt transparency. Item-to-method mapping, previous method-specific traces and LLM scores are withheld from this release.

The original three-expert study is complete (84 item reviews; 252 dimension ratings). Published aggregate results and a de-identified disagreement case are in the supplement. The original form and neutral item numbering are retained; response format remains visible. Old browser records are not silently migrated.

Dataset: oq-blind28-3374dd5b8c75

The new bounded repetition runner is supplied; the complete original workbench, raw teaching documents, private item mapping and identifiable reviewer exports are not uploaded. Historical commits may contain earlier demonstrations. This is preparation for an open-source release: code/data licensing and redistribution permissions still require confirmation; no blanket licence is asserted.

- prompts.html and prompt-protocol.json: exact global generation/evaluation instructions, settings, schemas and anonymised input templates. Comparative model scores and private mappings remain local during expert review.

Ratings are saved in the reviewer browser only. Reviewers must download a progress backup or completed ratings JSON and send the file to the study coordinator; there is no automatic collection backend. The form displays a local-only/not-sent notice, a backup-needed status, a permanent backup button and a final download/send reminder. Download initiation is not proof the file was saved by the browser. Existing item IDs, dataset version and stored ratings are retained.

Reviewer usability: continuous question positions alongside neutral IDs, automatic resume at the first unfinished question, nearby validation feedback, separate matching choices/rows, and completion detection even when questions are rated out of order. Backup restoration rejects duplicate IDs and conflicting records. No changes to questions, reference keys, rubric, dataset version or export schema.
