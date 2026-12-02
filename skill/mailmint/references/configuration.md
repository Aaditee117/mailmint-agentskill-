# Mailmint Configuration & Local Setup Reference

Mailmint stores all configuration, credentials, and personal data locally inside the Mailmint project directory.

---

## 1. Prerequisites

1. **Python 3.10+** with virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   # macOS / Linux:
   ./.venv/bin/python -m pip install -r requirements.txt
   ```
2. **Tectonic LaTeX Compiler** (required for `run.py resume` PDF compilation):
   - Place `tectonic.exe` in `tools/tectonic/` (Windows) or install `tectonic` anywhere on `PATH`.
   - First compile downloads LaTeX packages from the internet.

---

## 2. Gmail Credentials (`.env`)

Copy `.env.example` to `.env` and fill in your values locally:

```ini
GMAIL_USER=you@gmail.com
GMAIL_APP_PASSWORD=xxxxxxxxxxxxxxxx
```

- `GMAIL_APP_PASSWORD` is a 16-character **Google App Password** (<https://myaccount.google.com/apppasswords>), **not** your Google account password. Requires 2-Step Verification.
- Enable **IMAP** in Gmail settings for `run.py reconcile`.
- `.env` is git-ignored and never included in skill packages.

---

## 3. Personal Profile, Projects & Email Template

Run the interactive setup wizard (or use `python run.py ui` -> **Setup / Switch User**):

```bash
python run.py setup
```

This creates (git-ignored) personal files from the `.example` templates:
- `resume/profile.yaml` — contact info, links, education, skills, experience variants, certifications, achievements.
- `resume/projects.yaml` — project pool with `id`, `title`, `tech`, `tags`, and `bullets`.
- `template.txt` — default email template (`Subject:` line + body with placeholders `{first_name}`, `{last_name}`, `{full_name}`, `{company}`, `{role}`, `{job_id}`, `{notes}`, `{sender_name}`).

Existing files are backed up as `*.backup` before overwriting.

---

## 4. `config.yaml` Settings

| Section | Key | Purpose |
|---|---|---|
| `sender` | `name`, `reply_to`, `resume` | Display name, reply-to address, default PDF attachment |
| `send` | `min_delay_seconds`, `max_delay_seconds`, `max_per_day`, `max_per_run`, `smtp_host`, `smtp_port` | Rate limiting and Gmail SMTP (`smtp.gmail.com:587`) |
| `reconcile` | `imap_host`, `lookback_days` | Gmail IMAP (`imap.gmail.com`) and scan window |
| `dns` | `fallback_servers`, `timeout_seconds` | Public DNS fallbacks for MX lookups |
| `guess` | `default_sector`, `domain_tlds` | Pattern prior (`indian_services`, `indian_product`, `us_startup`, `us_enterprise`, `default`) |
| `paths` | `people`, `template`, `sent_log`, `learned` | Local CSV/JSON/template paths |
| `resume` | `output_dir`, `drive_dir` | Local output dir (`resumes`) and optional Google Drive sync path |
| `tracker` | `path` | Excel tracker path (default: `applications.xlsx`) |

---

## 5. Local State Files (Git-Ignored)

- `people.csv` — referral contacts
- `sent_log.csv` — send & bounce history (used for deduplication)
- `learned_patterns.json` — discovered domain & email patterns
- `applications.xlsx` — Excel application tracker (close in Excel before running `resume`)
- `resumes/` — generated `.pdf` and `.tex` files
