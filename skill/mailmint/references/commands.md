# Mailmint CLI Command Reference

All commands are invoked from the Mailmint root directory using the project's Python interpreter:

```bash
python run.py [--config CONFIG] <command> [options]
```

On Windows with a local venv:
```powershell
.\.venv\Scripts\python.exe run.py <command> [options]
```

Global option:
- `--config CONFIG`: Path to `config.yaml` (default: `config.yaml` alongside `run.py`).

---

## `setup`
First-run interactive wizard to create `resume/profile.yaml`, `resume/projects.yaml`, and `template.txt` (backs up existing files as `*.backup`).

- `--force`: Re-run setup even if a profile is already configured.

---

## `ui`
Launch the local Flask web interface (`http://127.0.0.1:5000`, bound to localhost only).

- `--port PORT`: Port number (default: `5000`).
- `--no-browser`: Start server without opening a browser tab.

---

## `resume`
Build a tailored one-page ATS-friendly LaTeX/PDF resume and log the application in `applications.xlsx`.

- `--company COMPANY`: Company name (used in filename and tracker). Required unless `--list-projects`.
- `--role ROLE`: Role title (used in filename, experience selection, and tracker). Required unless `--list-projects`.
- `--keywords KEYWORDS`: Comma-separated skills from the job description; ranks projects and certifications.
- `--projects PROJECTS`: Comma-separated project IDs to force (see `--list-projects`).
- `--max-projects N`: Maximum projects to include (default: `3`).
- `--summary SUMMARY`: Override career objective with a custom one-line summary.
- `--max-certs N`: Maximum certifications shown, pinned ones included (default: `6`).
- `--job-id JOB_ID`: Job / requisition ID (logged in tracker).
- `--apply-link APPLY_LINK`: Application URL (logged in tracker).
- `--jd-file JD_FILE`: Path to a text file containing the job description (used for objective/ATS/tracker).
- `--experience NAME`: Force an experience variant by name (default: chosen from role).
- `--list-projects`: List all available project IDs, titles, and tags, then exit.

Exit code `0` on 1-page PDF success; `1` on error or overflow (>1 page).

---

## `add`
Parse contact names (including pasted LinkedIn people-search text) and add one company's contacts to `people.csv`.

- `--company COMPANY` *(required)*: Company name as it should appear in `{company}`.
- `--domain DOMAIN`: Mail domain (e.g., `acme.com`). Supply when known.
- `--role ROLE`: Target role (`{role}`).
- `--job-id JOB_ID`: Requisition / job ID (`{job_id}`).
- `--sector SECTOR`: `indian_services` | `indian_product` | `us_startup` | `us_enterprise`.
- `--sample SAMPLE`: Known address at the company, ideally `'Full Name|addr@domain'`.
- `--notes NOTES`: Free text available as `{notes}`.
- `--names NAMES`: Names, newline- or comma-separated (omit to paste interactively).
- `--names-file NAMES_FILE`: Read names from a text file.
- `--yes`: Skip the confirmation prompt (only pass after user confirms parsed contacts).

---

## `discover`
Resolve company mail domains, MX mail providers, and email address patterns; writes `learned_patterns.json`.

- `--company COMPANY`: Scope to companies matching this case-insensitive substring.

---

## `preview`
Render every queued email and print recipient addresses and bodies. **Never sends emails.**

- `--template TEMPLATE`: Override configured template file.
- `--company COMPANY`: Scope to companies matching this substring.
- `--bodies N`: Number of full email bodies to print (default: `2`).
- `--out OUT`: Also write preview output to a text file.
- `--retry-bounced`: Include people whose earlier address bounced, using the next-best guess.
- `--resume RESUME`: Override `sender.resume` attachment for this invocation.

---

## `send`
Send queued referral emails via Gmail SMTP. **Dry-run by default unless `--live` is passed.**

- `--template TEMPLATE`: Override configured template file.
- `--company COMPANY`: Scope to companies matching this substring.
- `--live`: Actually send emails (without this flag, only simulates).
- `--yes`: Skip interactive confirmation prompt (only pass after explicit user approval in chat).
- `--limit N`: Cap emails sent in this run (overrides `send.max_per_run`).
- `--self-test`: Send one rendered message to your own `GMAIL_USER` address and stop.
- `--retry-bounced`: Retry bounced contacts using their next-best address guess.
- `--resume RESUME`: Override `sender.resume` attachment for this invocation.

---

## `compose`
Send a custom one-off email to any address without `people.csv`. **Dry-run unless `--live` is passed.**

- `--to TO` *(required, repeatable)*: Recipient address(es); repeat flag or comma-separate.
- `--subject SUBJECT`: Email subject line.
- `--body BODY`: Message body (use `\n` for newlines); omit to enter interactively.
- `--body-file BODY_FILE`: Read message body from a text file.
- `--attach ATTACH` *(repeatable)*: File path to attach.
- `--live`: Actually send.
- `--yes`: Skip interactive confirmation prompt.

---

## `reconcile`
Read Gmail inbox over IMAP to detect bounces, auto-replies, and human replies; updates `sent_log.csv` and `learned_patterns.json`.

- `--days N`: Lookback window in days (overrides `reconcile.lookback_days`).

---

## `status`
Display funnel metrics (attempted, bounced, delivered, auto-replied, replied), learned patterns, and daily send cap usage.

- `--company COMPANY`: Scope to companies matching this substring.
