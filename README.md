# Python Calculator

A simple local calculator app built with Python and `tkinter`.

## Features

- Type expressions like `1+2`, `3.5*4`, or `(10-4)/3`
- Press `Enter` or `=` to calculate
- Supports `+`, `-`, `*`, `/`, parentheses, and decimals
- Includes input validation and a small history panel

## Run locally

From PowerShell in this folder:

```powershell
d:/AIProjects/calculator/.venv/Scripts/python.exe main.py
```

## Run tests

```powershell
d:/AIProjects/calculator/.venv/Scripts/python.exe -m unittest discover -s tests -v
```

## Notes

- No external packages are required.
- This app intentionally avoids raw `eval` and uses a limited safe parser for arithmetic expressions.
