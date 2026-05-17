# 📝 List Compare Tool
A lightweight, user-friendly web application built with Python and Streamlit. This tool allows users to input two separate lists of text and instantly compare them to find items unique to each list, as well as items common to both. The order of items does not matter, and duplicate entries are ignored during comparison.

BTW Streamlit is an open-source Python library and framework that enables users to transform Python scripts into interactive web apps with minimal code. Basically it reads your Python file from top to bottom and converts each st.xxx() call into a real HTML/CSS/JS web element, taking care of UI w/out you doing anything.

## 🛠️ Prerequisites
Before you begin, ensure you have the following installed on your machine:

*   **Python:** Version 3.8 or higher is required. You can download it from [python.org](https://www.python.org/).

### Core Technologies Used
*   **Virtual Environments (`venv`):** Used to isolate project dependencies from your global system.
*   **Streamlit:** The framework used to build the interactive web interface.
*   **Pytest:** The framework used to execute unit tests and ensure code reliability.

## 🚀 Installation & Setup
Follow these step-by-step instructions to set up the project locally. 

### 1. Navigate to the Project Directory
Open your terminal (or Command Prompt / PowerShell) and navigate to the root folder of the project:
```bash
cd path/to/your/list-compare-tool
```

### 2. Create a Virtual Environment
It is highly recommended to run this project inside a virtual environment to prevent dependency conflicts. Run the following command to create a virtual environment named `.venv`:

**For macOS and Linux:**
```bash
python3 -m venv .venv
```
**For Windows:**
```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment
You must activate the virtual environment before installing packages or running the application.

**For macOS and Linux:**
```bash
source .venv/bin/activate
```
**For Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```
**For Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```
*(Note: Once activated, you will see `(.venv)` at the beginning of your terminal prompt.)*

### 4. Install Dependencies
With the virtual environment active, install the required packages (`streamlit` and `pytest`). 

If you have a `requirements.txt` file, run:
```bash
pip install -r requirements.txt
```

*If you do not have a `requirements.txt` file yet, you can install them manually and create one by running:*
```bash
pip install streamlit pytest
pip freeze > requirements.txt
```

---

## 💻 Running the Application
To launch the web interface, ensure your virtual environment is activated and run the following command from the project root:

```bash
streamlit run app.py
```

**What to expect:**
*   A local web server will start.
*   Your default web browser should automatically open to `http://localhost:8501`.
*   If it does not open automatically, you can manually click the link provided in your terminal.

---

## 🧪 Running the Tests

This project uses **Pytest** to ensure the comparison logic works correctly. 

To run the test suite, ensure your virtual environment is active and execute this command from the project root:

```bash
python -m pytest -v
```

---

## 📁 Project Structure
For reference, the project directory should look like this:

```text
list-compare-tool/
├── .venv/                  # Virtual environment (should be ignored in Git)
├── .gitignore              # git ignore file
├── app.py                  # Main Streamlit application and logic
├── requirements.txt        # List of project dependencies
├── README.md               # Project documentation
└── tests/                  # Directory containing all tests
    └── test_app.py         # Unit tests for the application
```