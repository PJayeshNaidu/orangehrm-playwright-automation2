# Regression test location

`test_automation.py` contains thirteen offline checks for matrix coverage, duplicate and unknown selections, workspace path containment, missing jobs/reports, zero executed scenarios, malformed Cucumber output, setup-exit accounting, SauceDemo selection, allowed target, and required credentials.

Run them with `python -m unittest discover -s tests -p test_automation.py -v`. The reused generator also provides `python recorded_journey_pipeline.py self-test`. The sample static checker in `tools/review/` checks basic file structure only. Actual synthetic browser execution evidence is recorded under scenario execution folders and described in IMPLEMENTATION_STATUS.md.

`test_playwright_reporting.py` adds three browser-free regression checks. It uses
temporary, explicitly mocked Python commands to verify native Playwright blob and
HTML generation, pass/fail propagation, Cucumber/PNG attachment merging, missing
selection handling and evidence-validation failures. No browser or real scenario
is executed. Install the framework Node dependencies first, then run:

```powershell
python -B -m unittest discover -s tests -p test_playwright_reporting.py -v
```

The mocks and generated reports live in temporary directories and are removed
after each check. These checks do not establish that a website journey passes.

