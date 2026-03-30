# OrangeHRM Automated Test Suite

## Project Overview

Automated end-to-end testing of the OrangeHRM web application using **pytest-BDD**, **Selenium WebDriver**, and **Page Object Model (POM)** design pattern.

**Application Under Test:** https://opensource-demo.orangehrmlive.com

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.9+ | Programming language |
| pytest | Test framework |
| pytest-BDD | BDD framework (Gherkin) |
| Selenium WebDriver | Browser automation |
| webdriver-manager | Automatic driver management |
| pandas | Excel and CSV data reading |
| PyYAML | YAML config loading |
| python-dotenv | Environment variable management |
| pytest-html | HTML report generation |
| allure-pytest | Allure report generation |

---

## Project Structure

```
Guvi-project-2/
│
├── config/                        ← Layer 1: Configuration
│   ├── __init__.py
│   ├── config.yaml                ← All settings (URL, browser, credentials)
│   └── config_loader.py           ← Typed Config object
│
├── features/                      ← Layer 2: BDD Scenarios (Gherkin)
│   ├── __init__.py
│   ├── login.feature              ← TC001, TC002, TC003, TC007
│   ├── navigation.feature         ← TC004
│   ├── user_management.feature    ← TC005, TC006
│   ├── my_info.feature            ← TC008
│   ├── leave.feature              ← TC009
│   └── claim.feature              ← TC010
│
├── pages/                         ← Layer 3: Page Object Model
│   ├── __init__.py
│   ├── Base_page.py               ← Parent class (all pages inherit)
│   ├── login_page.py
│   ├── Dashboard_page.py
│   ├── Admin_page.py
│   ├── My_info.py
│   ├── Leavepage.py
│   └── claim_page.py
│
├── tests/                         ← Layer 4: Step Definitions
│   ├── __init__.py
│   ├── conftest.py                ← Driver + fixtures + shared Given steps
│   ├── test_login_steps.py
│   ├── test_navigation_steps.py
│   ├── test_user_management_steps.py
│   ├── test_my_info_steps.py
│   ├── test_leave_steps.py
│   └── test_claim_steps.py
│
├── utils/                         ← Layer 5: Utilities
│   ├── __init__.py
│   ├── Driver_factory.py          ← Chrome / Firefox / Edge WebDriver
│   ├── data_reader.py             ← pandas Excel + CSV reader
│   └── helpers.py                 ← Waits, screenshots, assertions
│
├── data/                          ← Test data files
│   ├── login_data.xlsx            ← TC001 credentials (Excel)
│   └── login_data.csv             ← TC001 credentials (CSV)
│
├── reports/                       ← Auto-generated test outputs
│   ├── report.html                ← HTML report
│   ├── allure-results/            ← Allure report data
│   └── screenshots/               ← Failure screenshots
│
├── logs/                          ← Auto-generated logs
│   └── test_run.log
│
├── pytest.ini                     ← pytest + pytest-BDD config
├── requirements.txt               ← All dependencies
└── .env                           ← Secret overrides (not in git)
```

---

## Test Cases

| TC ID | Scenario | Feature File | Tags |
|-------|----------|-------------|------|
| TC001 | Validate login with multiple credentials (Excel + CSV) | login.feature | @regression @login |
| TC002 | Verify home URL is accessible | login.feature | @smoke @login |
| TC003 | Validate presence of login input fields | login.feature | @smoke @login |
| TC004 | Verify visibility and clickability of menu items | navigation.feature | @regression @navigation |
| TC005 | Create new user and validate login | user_management.feature | @regression @user_mgmt |
| TC006 | Validate new user in admin list | user_management.feature | @regression @user_mgmt |
| TC007 | Verify forgot password link functionality | login.feature | @regression @login |
| TC008 | Validate My Info sub-menu items | my_info.feature | @regression @my_info |
| TC009 | Assign leave to employee and verify | leave.feature | @regression @leave |
| TC010 | Initiate and submit claim request | claim.feature | @regression @claim |

---

## Prerequisites

- Python 3.9 or above
- Microsoft Edge / Google Chrome / Mozilla Firefox installed
- pip (Python package manager)
- Allure CLI installed (for Allure reports)
- Internet connection (for OrangeHRM demo site access)

---

## Setup and Installation

### Step 1 — Clone the repository
```bash
git clone <your-repo-url>
cd Guvi-project-2
```

### Step 2 — Create virtual environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Configure PyCharm
```
Right-click project root folder
→ Mark Directory as
→ Sources Root
```

### Step 5 — Verify configuration
Open config/config.yaml and verify settings match your environment.

---

## Running Tests

### Run all tests
```bash
pytest -v
```

### Run by marker
```bash
pytest -m smoke -v
pytest -m login -v
pytest -m regression -v
pytest -m navigation -v
pytest -m user_mgmt -v
pytest -m my_info -v
pytest -m leave -v
pytest -m claim -v
```

### Run specific feature file
```bash
pytest tests/test_login_steps.py -v
pytest tests/test_navigation_steps.py -v
pytest tests/test_user_management_steps.py -v
pytest tests/test_my_info_steps.py -v
pytest tests/test_leave_steps.py -v
pytest tests/test_claim_steps.py -v
```

### Run with different browser
```bash
set BROWSER=chrome && pytest -v
set BROWSER=firefox && pytest -v
set BROWSER=edge && pytest -v
```

### Run in headless mode
```bash
set HEADLESS=true && pytest -v
```

---

## Reports

### HTML Report
```bash
pytest -v --html=reports/report.html --self-contained-html
```

### Allure Report
```bash
pytest -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

### Specific feature Allure report
```bash
pytest tests/test_leave_steps.py -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## Configuration

All settings live in config/config.yaml:

```yaml
application:
  base_url: "https://opensource-demo.orangehrmlive.com"
  login_path: "/web/index.php/auth/login"

credentials:
  admin_username: "Admin"
  admin_password: "admin123"

browser:
  name: "edge"
  headless: false
  window_size: "1920,1080"
  implicit_wait: 10
  explicit_wait: 30
```

To override for CI/CD use .env file:
```
ADMIN_PASSWORD=my_secure_password
BROWSER=chrome
HEADLESS=true
```

---

## Data-Driven Testing (TC001)

TC001 reads login credentials from both Excel and CSV:

| sno | test_case_id | user_name | password | expected_result |
|-----|-------------|-----------|----------|----------------|
| 1 | TC001 | Admin | admin123 | success |
| 2 | TC002 | user1 | user1@123 | failure |
| 3 | TC003 | user2 | user2@123 | failure |
| 4 | TC004 | user3 | user3@123 | failure |
| 5 | TC005 | wrong_user | wrong_pass | failure |

To add new test cases — simply add rows to data/login_data.xlsx or data/login_data.csv. No code changes needed.

---

## Design Principles

| Principle | Implementation |
|-----------|---------------|
| Page Object Model | All UI interactions in page classes |
| YAML-first config | Zero hardcoded values in test code |
| Explicit Waits | WebDriverWait throughout |
| OOP Inheritance | BasePage parent — all pages inherit |
| BDD Gherkin | Plain English using "the user" convention |
| Data-driven | Excel + CSV via pandas for TC001 |
| Auto-screenshot | Captured on every test failure |
| Logging | Full DEBUG log in logs/test_run.log |
| Browser isolation | Fresh browser per scenario |
| Markers | @smoke, @regression etc. for selective runs |

---

## Troubleshooting

| Issue | Solution |
|-------|---------|
| SessionNotCreatedException | pip install --upgrade webdriver-manager |
| StepDefinitionNotFoundError | Check step text matches feature file exactly |
| Connection Error | Check internet and base_url in config.yaml |
| AttributeError no attribute | Check method is inside class with correct indentation |
| PyCharm red underlines | Mark project root as Sources Root |
| ModuleNotFoundError | Add __init__.py to make folder a package |

---

## GitHub Submission

```bash
git init
git add .
git commit -m "OrangeHRM automated test suite — pytest-BDD + Selenium + POM"
git remote add origin <your-repo-url>
git push -u origin main
```

Add to .gitignore before pushing:
```
.env
.venv/
__pycache__/
reports/
logs/
*.pyc
```
