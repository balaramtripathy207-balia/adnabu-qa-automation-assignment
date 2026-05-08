# AdNabu QA Automation Assignment

## Overview
This project automates the product search and add-to-cart functionality of the AdNabu Test Store using Python, Selenium, and Pytest.

The automation framework is designed using the Page Object Model (POM) approach for better readability, reusability, and maintainability.

---

## Tech Stack
- Python
- Selenium WebDriver
- Pytest
- pytest-html

---

## Framework Features
- Page Object Model (POM) design
- Reusable page classes
- Explicit waits used (no hardcoded sleeps)
- HTML report generation
- Modular and readable code structure

---

## Project Structure

```text
AdNabu-QA-Assignment/
│
├── pages/
│   ├── login_page.py
│   ├── search_page.py
│   └── cart_page.py
│
├── reports/
│   ├── report.html
│   └── test_execution_screenshot.png
│
├── testcases/
│   └── AdNabu_TestCases.xlsx
│
├── tests/
│   └── test_add_to_cart.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Automated Scenario
The following scenario has been automated:

1. Open AdNabu Test Store
2. Search for a product
3. Add the product to the cart
4. Verify the product is added successfully

---

## Test Design
The repository also includes:
- Product Search test cases
- Add to Cart test cases
- Positive scenarios
- Negative scenarios
- Edge case scenarios

Location:
```text
testcases/AdNabu_TestCases.xlsx
```

---

## Setup Instructions

### Clone Repository

```bash
git clone https://github.com/balaramtripathy207-balia/adnabu-qa-automation-assignment.git
```

---

### Navigate to Project Folder

```bash
cd adnabu-qa-automation-assignment
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Automated Tests

```bash
pytest
```

---

## Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

---

## Report Location

Generated report available at:

```text
reports/report.html
```

---

## Key Implementation Details
- Explicit waits are used instead of hardcoded sleeps
- Code is modular and maintainable
- Separate page classes used for better organization
- Pytest fixtures handled through `conftest.py`

---

## Author

**Balaram Tripathy**  
QA Automation Engineer  
Python | Selenium | Pytest