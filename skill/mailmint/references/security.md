# Mailmint Security & Privacy Guardrails

## 1. Credential Protection
- Gmail credentials (`GMAIL_USER`, `GMAIL_APP_PASSWORD`) live **only** in the user's local `.env` file.
- **Never** ask the user to paste their Gmail password or App Password into an AI conversation.
- **Never** read, print, log, or transmit `.env` contents.
- Mailmint's `Credentials.__repr__` masks `app_password` in tracebacks and logs.

## 2. Personal Data & Local Control
- Personal files (`resume/profile.yaml`, `resume/projects.yaml`, `template.txt`, `people.csv`, `sent_log.csv`, `learned_patterns.json`, `applications.xlsx`, generated PDFs/LaTeX) remain strictly on the user's local machine.
- Do not upload personal resume data or application history to Agensi or third-party services.

## 3. Email Sending Safeguards
- `send` and `compose` are **dry-run by default** (`--live` is required to send).
- **Mandatory preview & approval:** Always run `preview` and show all recipients, addresses, subjects, attachments, and bodies before asking for explicit confirmation to run `--live`.
- **Guessed addresses:** Never send to guessed email addresses without explicit user approval.
- **Rate limits & deduplication:** Never bypass `send.max_per_day`, `send.max_per_run`, randomized inter-email delays, or `sent_log.csv` duplicate checks.
- **Single-recipient enforcement:** Mailmint sends one message per recipient; never batch multiple recipients on one email.

## 4. Marketplace Packaging Exclusions
Any packaged skill archive (`mailmint-skill.zip`) MUST exclude:
- `.env` and any credentials
- `resume/profile.yaml`, `resume/projects.yaml`, `template.txt`
- `people.csv`, `sent_log.csv`, `learned_patterns.json`, `applications.xlsx`
- `resumes/`, `*.pdf`, `*.backup`, `_scratch/`
- `.venv/`, `venv/`, `__pycache__/`, `tools/`
