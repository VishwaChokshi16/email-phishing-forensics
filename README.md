# Email and Phishing Attack Digital Forensics Analyzer

A beginner-friendly Streamlit app for viewing saved `.eml` email files. It displays basic email fields, raw headers, and the plain-text body.

> **Educational use:** This app does not determine whether a message is safe or malicious. Treat suspicious messages carefully; do not open unknown links or attachments.

## Features

- Upload `.eml` files
- View From, To, Date, and Subject fields
- Inspect raw headers and the plain-text body
- Practice with a synthetic demo email
- Colored layout with subtle animations

## Tech stack

- Python
- Streamlit
- Python standard library `email` parser

**Live app:** [Open the Email Forensics Analyzer](https://email-phishing-forensics-dtbaz5fzjokgahvqtrm8oq.streamlit.app/)

## Run locally

Requirements: Python 3.10+ recommended.

1. Clone the repository:

   ```bash
   git clone https://github.com/VishwaChokshi16/email-phishing-forensics.git
   cd email-phishing-forensics
   ```

   Or download the repository ZIP from GitHub (**Code → Download ZIP**) and open the extracted folder in Antigravity.

2. Create and activate a virtual environment.

   Windows PowerShell:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal and retry.

   macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install requirements and start the app:

   ```bash
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```

   Open the local URL Streamlit prints (usually `http://localhost:8501`). Press **Ctrl+C** in the terminal to stop it.

## Try the sample

Upload `sample-phishing-demo.eml` from this folder. It is synthetic, uses the reserved `.test` domain, and contains no real links or attachments.

## Files

- `app.py` — Streamlit application
- `requirements.txt` — Python dependency list
- `sample-phishing-demo.eml` — harmless practice email

## Limitations

This starter app only displays message content. It does not validate SPF/DKIM/DMARC, scan attachments, check URLs against threat feeds, or assign a reliable risk score. Email headers can be forged, so displayed information requires human review.

## License

No license has been added. Please ask the repository owner before reusing or distributing the project.
