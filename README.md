# AdNabu QA Automation Assignment

## Author

**Balaram Tripathy**  
QA Automation Engineer  
Python | Selenium | Pytest

## Overview
This project automates the product search and add-to-cart functionality of the AdNabu Test Store using Python, Selenium, and Pytest.

## Tech Stack
- Python
- Selenium
- Pytest
- pytest-html

## Framework Design
- Page Object Model (POM)
- Modular structure
- Explicit waits
- HTML reporting

## Project Structure

```text
pages/
tests/
reports/
testcases/
```

## Setup Instructions

### Clone Repository
```bash
git clone <repo-link>
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Tests
```bash
pytest
```

### Generate Report
```bash
pytest --html=reports/report.html --self-contained-html
```

## Automated Scenario
- Search product
- Add product to cart successfully

## Report
HTML report available inside:
```text
reports/report.html
```