# RubriCraft

A small command-line scorer for weighted assessment rubrics. Define criteria once in JSON, enter scores separately, and get a reproducible breakdown with each criterion's contribution to the final percentage.

![Workflow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-brightgreen) ![License](https://img.shields.io/badge/License-MIT-green)

## Features
- Validate that criterion weights total exactly 100%.
- Enforce each criterion's maximum score.
- Calculate weighted percentages without rounding away the raw values.
- Reject missing, duplicate and unexpected score keys.
- Export a machine-readable JSON breakdown.

## Quick start

Create `rubric.json`:
```json
{"title":"Project report","criteria":[
  {"name":"Research","weight":40,"max_score":10},
  {"name":"Clarity","weight":35,"max_score":10},
  {"name":"Sources","weight":25,"max_score":5}
]}
```

Create `scores.json`:
```json
{"Research":8,"Clarity":9,"Sources":4}
```

Run `python3 main.py rubric.json scores.json --json`.

## Requirements
Python 3.10+. No third-party dependencies.

## Tests
Run `python3 -m unittest discover -s tests -v`.

## Scope
RubriCraft calculates the rubric you define; it does not judge work automatically or prescribe grades. Review the rubric and scoring policy before using the result.

## Layout
```text
main.py
tests/test_main.py
assets/flow.svg
.github/workflows/test.yml
```

## Contributing
Add a test for every new validation rule and include a minimal example rubric in bug reports.

## License
MIT.
