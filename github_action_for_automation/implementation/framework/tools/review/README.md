# Example review tools

These simple files demonstrate the expected locations and interfaces. They are not copies of the full framework review engine.

- `journey_static_check.js`: basic file and content structure checks, with no browser launch.
- `validate_journey.py`: writes input hashes and a pending report; always exits 2 and never grants semantic approval.
- `knowledge.py`: reads the synthetic notes in `validation/knowledge.sqlite` without modifying the database.

Replace these examples with the real framework tools when integrating that repository. Do not use structural success to claim `preexecution_reviewed`, complete bindings, live selector validity, or a successful application journey.

