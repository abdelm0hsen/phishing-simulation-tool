# Phishing simulation tool

A local-only training demo that shows how a fake login page captures input, then shows the person what just happened. Built for awareness sessions: the value is the "that was me, and it took four seconds" moment, not the capture.

## Ethics first

- Runs on `127.0.0.1` only. Do not deploy it anywhere public.
- Collects demo input locally to `captured_inputs.csv` for the training session, then delete it.
- Never point it at real credentials, real colleagues or a real domain.
- Any real awareness programme needs written sign-off from the organisation running it.

## Run

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`, submit the demo form, and the page shows the warning message and the captured values.

## What it demonstrates

1. How convincing a plain HTML login form is with no branding at all.
2. Which fields people fill without checking the URL.
3. Why the warning has to arrive immediately, while the person still remembers clicking.

## Limitations

- Single page, no campaign tracking, no reporting metrics.
- No URL inspection or sender-spoofing component, so it covers credential phishing only.
- Stores captured input in plaintext CSV, which is acceptable for a throwaway demo and not for anything real.

## Next

Add a "spot the difference" comparison against a real login page, and a short quiz at the end.
