# SauceDemo Test Automation Framework

UI automation for the login flow of [SauceDemo](https://www.saucedemo.com), built with Python, Selenium and pytest.

## Tech stack

- Python
- Selenium WebDriver (Chrome)
- pytest and pytest-html
- xlrd (Excel test data)
- Page Object Model

## Project structure

```
pages/          Page classes (locators and actions)
test_cases/     pytest test files
test_data/      Excel input data
utilities/      Helpers, such as the Excel reader
reports/        HTML test reports
screenshots/    Captured screenshots
conftest.py     Shared fixtures
pytest.ini      pytest settings
```

## Setup

```powershell
git clone https://github.com/thegolusingh/Framework_M26.git
cd Framework_M26
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Run the tests

```powershell
python -m pytest
```

The HTML report is saved to `reports/saucedemo_reports.html`.