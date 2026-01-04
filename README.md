# Day 6 PLUS – API Tests with Pytest

This is a learning project created to practice API testing in Python using Pytest.

The goal of this project is to understand how API tests are structured, how fixtures work,
how to parametrize tests, and how to validate API responses.

---

## Tech stack

- Python
- Pytest
- Requests
- JSON Schema (`jsonschema`)
- Pytest HTML Report
- Basic logging

---

## What is covered in this project

- API client implemented as a class
- GET and POST API tests
- Pytest fixtures (`conftest.py`)
- Fixture with `yield` (setup / teardown)
- Parametrized tests (`@pytest.mark.parametrize`)
- Positive and basic negative test cases
- JSON Schema validation
- Basic request/response logging
- HTML test report generation

---

## Project structure

.
├── api/
│   ├── __init__.py
│   └── client.py
├── tests/
│   └── test_products.py
├── schemas/
│   └── product_schema.json
├── reports/
│   └── report.html
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md

---

## How to run tests locally

1. Create virtual environment:

python -m venv venv
source venv/bin/activate

2. Install dependencies:

pip install -r requirements.txt

3. Run tests with HTML report:

pytest --html=reports/report.html --self-contained-html

After the run, the HTML report will be available in the `reports/` directory.

---

## Notes

This project uses a public fake API, so some negative test cases may not behave
like a real production API (for example, missing validation for incorrect input).
The focus of this project is learning test structure and Pytest features.
