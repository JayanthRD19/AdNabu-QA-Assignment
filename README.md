# AdNabu QA Assignment

## Project Overview
This repository contains the manual test cases and automated test script for the AdNabu Test Store.

## Task 1: Test Design
Manual test cases for Product Search and Add to Cart can be found in `Manual_Test_Cases.md`.

## Task 2: Test Automation
The automation script covers the scenario: **Search for a product and add it to the cart.**

### Tech Stack
- Python 3.12
- Selenium WebDriver
- Pytest
- Page Object Model (POM) Design Pattern

### Setup Instructions
1. Clone the repository: `git clone <your-repo-url>`
2. Navigate to directory: `cd AdNabu_QA_Assignment`
3. Install dependencies: `pip install -r requirements.txt`

### How to Run Tests
To run the automated test and generate an HTML report:
```bash
export PYTHONPATH=$PYTHONPATH:.
pytest tests/test_add_to_cart.py --html=report.html --self-contained-html