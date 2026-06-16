# brianIsAmpedUP

SauceDemo Automation Framework

This project contains automated UI tests for the SauceDemo application using:
•	Python
•	Pytest
•	Playwright

The framework validates the following flows:
•	Login / Logout
•	Product Listing and Sorting
•	Shopping Cart Behaviors
•	Checkout Scenarios
________________________________________
Prerequisites
Install the following before cloning the project:
Python
Download and install Python 3.10+.
Verify installation:
python --version
or
py --version
Git
Install Git and verify:
git --version
________________________________________
Clone the Repository
Open a terminal and run:
git clone <repository-url>
Navigate into the project directory:
cd <repository-folder>
________________________________________
Create a Virtual Environment
Windows
python -m venv .venv
.venv\Scripts\activate
macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
________________________________________
Install Dependencies
Install packages from requirements.txt:
pip install -r requirements.txt
________________________________________
Install Playwright Browsers
Run:
playwright install
or
python -m playwright install
________________________________________
Execute Tests
Run All Tests
pytest
Run Tests in Headed Mode
pytest --headed
Run a Specific Test File
pytest tests/test_login.py
pytest tests/checkout.py
pytest tests/test_login.py
Run Tests Verbosely
pytest -v
________________________________________
Project Structure
project-root/
│
├── tests/
├── data/
├── utils/
├── documents/
├── recordings/
├── reports/
├── scripts
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
________________________________________
Test Reports
After execution, review the console output to see:
•	Passed tests
•	Failed tests
•	Execution summary
________________________________________

Troubleshooting:

Git Is Not Recognized
Verify Git is installed and added to PATH:
git --version

Pip Is Not Recognized
Use:
python -m pip install -r requirements.txt

Playwright Browser Missing
Run:
playwright install

Activate Virtual Environment Again
Windows:
.venv\Scripts\activate
macOS/Linux:
source .venv/bin/activate

