# Regression test location

`test_automation.py` contains thirteen offline checks for matrix coverage, duplicate and unknown selections, workspace path containment, missing jobs/reports, zero executed scenarios, malformed Cucumber output, setup-exit accounting, SauceDemo selection, allowed target, and required credentials.

Run them with `python -m unittest discover -s tests -p test_automation.py -v`. The reused generator also provides `python recorded_journey_pipeline.py self-test`. The sample static checker in `tools/review/` checks basic file structure only. Actual synthetic browser execution evidence is recorded under scenario execution folders and described in IMPLEMENTATION_STATUS.md.

