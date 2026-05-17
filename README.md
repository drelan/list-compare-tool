# List Comparison App

A simple Streamlit application that compares two lists of data and groups the results into three categories:

- **In Both**: items found in both List 1 and List 2
- **Only in List 1**: items found only in List 1
- **Only in List 2**: items found only in List 2

The order of items does not matter, and duplicate entries are ignored during comparison.

BTW Streamlit is an open-source Python library and framework that enables users to transform Python scripts into interactive web apps with minimal code. Basically it reads your Python file from top to bottom and converts each st.xxx() call into a real HTML/CSS/JS web element, taking care of UI w/out you doing anything.

------------------------------------------------------------------------------

## Features

- Two side-by-side input boxes
- Supports:
  - one item per line
  - comma-separated items
  - mixed commas and newlines
- Clean output grouped into three comparison buckets
- Unit tests included with pytest

------------------------------------------------------------------------------

## Project Structure

```
list-compare-streamlit/
├── app.py
├── README.md
├── .gitignore
├── requirements.txt
└── tests/
    └── test_app.py
```

------------------------------------------------------------------------------
## How to run?
```streamlit run app.py```

## Running unit tests
```python -m pytest -v```