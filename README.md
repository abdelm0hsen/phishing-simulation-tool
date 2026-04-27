# Phishing Simulation Tool

A local-only awareness project that demonstrates how fake login pages can capture sensitive input. This project is for cybersecurity training and user awareness.

## Important

- Use only in controlled, ethical training environments
- Do not host publicly
- Do not collect real credentials

## Features

- Fake login page simulation
- Local credential capture to CSV for demonstration
- Immediate warning message after submission

## Project Structure

```
phishing-simulation-tool/
  app.py
  templates/
    login.html
  requirements.txt
  README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

Captured demo input is stored in `captured_inputs.csv`.

## Learning Outcomes

- Social engineering awareness
- Form data handling in Flask
- Safe training simulation practices
