# Whitebox tests addon

Copy the files under `tests/` into your project root `tests/` directory.

Run:

```bash
mkdir -p src/tests_report
pytest -q \
  --html=src/tests_report/pytest_report.html --self-contained-html \
  --cov=src/nf_app --cov-branch \
  --cov-report=term-missing \
  --cov-report=html:src/tests_report/coverage_html
```
