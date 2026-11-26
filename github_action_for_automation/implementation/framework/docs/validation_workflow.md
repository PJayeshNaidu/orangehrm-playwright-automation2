# Starter validation workflow

The current example cases are synthetic and have not completed semantic review or browser execution.

1. Inspect the selected raw JSON and both source reports under `inputs/`.
2. Preserve `generated/` as the actual generator output for those inputs.
3. Make future reviewed corrections only in `refined/`, preserving a correction audit.
4. Use the real framework's inventory and semantic-review schema when it is available.
5. Bind review decisions to the current input and bundle hashes.
6. Preserve a unique execution attempt only after an execution actually occurs.

The local `validate_journey.py` is a non-approving example and returns exit code 2 with `review_pending`. It does not implement the full framework's review schema, SQLite history integration, or gated browser execution. Adding a semantic-review file to this scaffold cannot turn that tool into a production validator.

There is no fabricated semantic-review.json, successful report, screenshot, or execution attempt in this starter. A feature, copied bundle, or structural check is not evidence of a completed live journey.

