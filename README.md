# AdNabu Quality Assurance Engineering Assignment

This repository contains the complete technical assessment for the QA Engineer position at AdNabu. It includes a high-quality manual test design and a modular automation framework built with Python and Selenium.

---

# 🔗 Repository Information

Public Link:  
https://github.com/JayanthRD19/AdNabu-QA-Assignment

---

# 📂 Project Structure

The automation framework follows the **Page Object Model (POM)** design pattern, ensuring that locators and test logic are separated for better maintainability.

```
AdNabu-QA-Assignment/
├── pages/               # Page Object Model (Locators and Actions)
│   ├── base_page.py     # Generic methods, explicit waits, and JS click executors
│   ├── login_page.py    # Shopify password bypass logic
│   ├── search_page.py   # Product search modal functionality
│   └── product_page.py  # Product details and Cart validation
├── tests/               # Test Suite
│   └── test_add_to_cart.py
├── Manual_Test_Cases.md # Task 1: Documented manual test scenarios
├── report.html          # Task 2: Execution report (Self-contained HTML)
├── requirements.txt     # Python project dependencies
└── README.md            # Setup and execution documentation
```

---

# 📝 Manual Test Cases (Task 1)

As part of the assignment, I created **12 well-structured manual test cases** covering the following functionalities:

### Product Search
- Valid product search
- Partial keyword search
- Invalid product search
- Special character search
- Empty search input (edge case)
- Long input validation (edge case)

### Add to Cart
- Adding an in-stock product to the cart
- Adding multiple quantities
- Attempting to add a sold-out product
- Adding a product without selecting required variants
- Boundary quantity validation (edge case)
- Rapid multiple clicks on "Add to Cart" (edge case)

These test cases include **positive, negative, and edge case scenarios** to ensure strong test coverage of the core e-commerce workflows.

You can view the detailed manual test cases here:

👉 [Manual_Test_Cases.md](Manual_Test_Cases.md)

---

# 🤖 Test Automation (Task 2)

The automated test validates the **end-to-end user flow**:

Search for a product → Open product page → Add the product to the cart

### Key Technical Implementations

**Explicit Waits**

The framework uses `WebDriverWait` to dynamically wait for elements instead of using hardcoded delays.

**Robust Element Interaction**

JavaScript executor (`execute_script`) is used where necessary to handle Shopify UI overlays and sticky elements.

**Page Object Model**

The automation follows a modular **POM architecture**, separating:

- Page locators
- Page actions
- Test logic

This improves **maintainability, scalability, and readability**.

---

# 🛠️ Setup and Installation

Follow the steps below to run the project locally.

### 1. Clone the Repository

```
git clone https://github.com/JayanthRD19/AdNabu-QA-Assignment.git
cd AdNabu-QA-Assignment
```

### 2. Install Dependencies

Ensure **Python 3.12+** is installed.

Then install the required packages:

```
pip install -r requirements.txt
```

---

# 📌 Prerequisites

Before running the automation:

- Google Chrome browser must be installed
- The `webdriver-manager` library automatically downloads and configures the correct ChromeDriver

---

# 🚀 How to Run the Automated Tests

Run the following commands in your terminal.

### Step 1 — Set Python Path (Linux/macOS)

```
export PYTHONPATH=$PYTHONPATH:.
```

### Step 2 — Execute Tests and Generate HTML Report

```
pytest tests/test_add_to_cart.py --html=report.html --self-contained-html -v -s
```

---

# 📊 Test Reports

Execution results are generated in a **self-contained HTML report**.

Report Name:  
`report.html`

Location:  
Project root directory

How to View:

1. Download the file
2. Open it in any modern web browser

The report contains:

- Test execution logs
- Pass/Fail status
- Execution timestamps
- Detailed execution summary

---

# 👨‍💻 Candidate Information

Name:  
Jayanth SK

Role:  
Quality Assurance Engineer (Applicant)