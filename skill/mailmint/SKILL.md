---
name: mailmint
description: >-
  Automate job applications and referral outreach using the local Mailmint Python
  application. Use when the user asks to generate a tailored one-page LaTeX/PDF
  resume, track job applications in Excel, add referral contacts, discover or
  infer corporate email patterns, preview or send referral emails via Gmail,
  reconcile email bounces and replies, check application status, launch the
  Mailmint web UI, or discover jobs and feed them into Mailmint. Do NOT use to
  rewrite Mailmint internals or send emails without explicit user approval.
license: MIT
compatibility: >-
  Requires Python 3.10+, a local Mailmint installation (run.py), Tectonic LaTeX
  compiler (for PDF resume builds), and a local .env with Gmail App Password.
  Designed for local CLI/IDE agents (Claude Code, Codex, Cursor) with shell access.
metadata:
  author: Mailmint
  version: "1.0.0"
  category: career-productivity
---

# Mailmint Agent Skill

Mailmint is a **local-first job-application and referral-outreach assistant** (`run.py`).
This skill is an **interface to the user's existing local Mailmint installation** — it
never replaces, rewrites, or bypasses Mailmint's resume builder, LaTeX template,
Excel tracker, pattern inference, Gmail sender, or bounce reconciliation.

---

## 1. Environment & Command Invocation

Before running any command, locate the user's Mailmint directory (the folder
containing `run.py` and `config.yaml` — typically the current workspace root or
`./Mailmint`). Run all commands from inside that directory.

Choose the Python interpreter in this order:
1. Windows venv: `.\.venv\Scripts\python.exe run.py <command> ...`
2. macOS/Linux venv: `./.venv/bin/python run.py <command> ...`
3. System Python fallback: `python run.py <command> ...`

If Mailmint is not yet configured (`resume/profile.yaml`, `resume/projects.yaml`,
`template.txt`, or `.env` missing), guide the user to run `python run.py setup` or
`python run.py ui` locally (see `references/configuration.md`).

> **Cloud / Hosted Agent Limitation:** Agensi skills run inside the connected
> agent's environment. If you are running in a cloud-only session without access
> to the user's local filesystem or shell, inform the user that Mailmint requires
> local execution (e.g., via Claude Code, Codex, or Cursor on their machine) so
> their `.env`, resumes, and `applications.xlsx` remain local.

---

## 2. Intent Routing

Map the user's natural-language request to the exact Mailmint workflow:

| User Intent | Workflow | Mailmint Command |
|---|---|---|
| Generate a tailored resume for a job | **Workflow A** | `python run.py resume --company ... --role ... --keywords ... --jd-file ...` |
| Add referral contacts for a company | **Workflow B** | `python run.py add --company ... --domain ... --role ... --job-id ...` |
| Discover / infer company email patterns | **Workflow C** | `python run.py discover --company ...` |
| Preview referral emails (no sending) | **Workflow D** | `python run.py preview --company ...` |
| Send referral emails via Gmail | **Workflow E** | `python run.py send --company ... --live` *(requires approval)* |
| Send a one-off custom email | **Custom Mail** | `python run.py compose --to ... --subject ... --body ...` |
| Check bounces and replies in Gmail | **Workflow F** | `python run.py reconcile` |
| Check application & outreach progress | **Workflow G** | `python run.py status` |
| Open the local web interface | **Workflow H** | `python run.py ui` |
| Search external job boards (optional) | **Workflow I** | External Agensi MCP job tools -> `python run.py resume ...` |

For full flag references and detailed step-by-step instructions, read:
- `references/commands.md`
- `references/workflows.md`
- `references/configuration.md`
- `references/security.md`

---

## 3. Core Workflows & Guardrails

### Workflow A: Generate a Tailored Resume
1. Ensure you have the **job description** (ask if missing), **company name**, and **role title**. Also collect **job ID** and **apply link** if available.
2. Save the job description to a temporary text file (e.g., `jd.txt`) and extract relevant technical skills/keywords as a comma-separated list.
3. Run:
   ```bash
   python run.py resume --company "<Company>" --role "<Role>" --keywords "<k1,k2,...>" --jd-file jd.txt
   ```
   (Pass `--job-id "<ID>"` and `--apply-link "<URL>"` when provided.)
4. Validate output: confirm `Pages : 1` (exit code `0`), verify both the `.pdf` and `.tex` files exist in `resumes/`, and confirm the `Tracker :` line shows `applications.xlsx` was updated (or report if Excel had the file locked).
5. Present the output paths, selected projects/experience, ATS keyword match summary, and Google Drive copy status (if configured).

### Workflow B: Add Referral Contacts
1. Collect **company name**, **email domain** (if known), **role**, **job ID** (optional), and **contact names** (e.g., pasted from LinkedIn).
2. Write names to a temporary file or pass `--names` so the existing LinkedIn name parser in Mailmint processes them.
3. Preview the parsed contacts with the user and **ask for confirmation before saving** to `people.csv` (or let `run.py add` prompt interactively; only pass `--yes` after the user confirms the parsed list).
4. Example:
   ```bash
   python run.py add --company "<Company>" --domain <domain.com> --role "<Role>" --job-id "<ID>" --names-file names.txt --yes
   ```

### Workflow C: Discover Email Patterns
1. Identify the company and check if a confirmed sample email (`"Full Name|addr@domain.com"`) is available.
2. Run:
   ```bash
   python run.py discover --company "<Company>"
   ```
3. Clearly distinguish **confirmed patterns** (derived from a sample email) from **estimated/guessed patterns** (derived from sector priors or base rates). Never claim a guessed mailbox is verified.

### Workflow D: Preview Referral Emails
1. Run:
   ```bash
   python run.py preview --company "<Company>"
   ```
   (Use `--bodies N` to show more full bodies if needed, or `--resume <path>` to attach a specific tailored resume.)
2. Display the recipient address, subject, attachment, and full message body for the user to review and optionally modify.
3. **Previewing must never send emails.**

### Workflow E: Send Referral Emails (Strict Confirmation Gate)
1. **Always run `preview` first** and show all recipients, addresses (noting whether confirmed or guessed), subjects, attachments, and complete email bodies.
2. Explicitly inform the user that proceeding will **send real emails** through their Gmail account.
3. **Obtain explicit user confirmation** before executing `--live`.
   - Never send emails automatically.
   - Never send to guessed addresses without explicit user approval.
   - Never bypass `send.max_per_day`, `send.max_per_run`, or `sent_log.csv` duplicate prevention.
4. Only after explicit approval, run:
   ```bash
   python run.py send --company "<Company>" --live --yes
   ```
   (Use `--self-test` first if the user wants to test delivery to their own inbox.)
5. Report the exact command outcome (sent count, skipped/capped count, errors).

### Workflow F: Reconcile Bounces and Replies
1. Run:
   ```bash
   python run.py reconcile
   ```
   (Optional: `--days N` to override `reconcile.lookback_days`.)
2. Summarize **attempted**, **bounced**, **delivered**, **auto-replied**, and **human-replied** contacts.
3. Explicitly note that **no bounce does not confirm delivery or reading** — corporate filters may quarantine messages silently.

### Workflow G: Application Status
1. Run:
   ```bash
   python run.py status
   ```
   (Optional: `--company "<Company>"` to scope to one company.)
2. Present the outreach funnel, learned patterns, and remaining daily send quota clearly.

### Workflow H: Web Interface
When the user prefers the visual web UI, explain how to launch it:
```bash
python run.py ui
```
(Opens `http://127.0.0.1:5000` bound to localhost only; use `--no-browser` or `--port <N>` if needed.)

### Workflow I: Optional Job Discovery (Agensi External Tools)
If the user asks to find jobs first and the connected agent has external job-search tools (such as **Google Jobs**, **Y Combinator**, **Indeed**, or **company info** via Agensi MCP):
1. Check which job-search tools are actually available — do not assume all are installed.
2. Check whether a tool incurs API/credit charges. **Never make paid API calls without explicit user approval.**
3. Present matching jobs with **title, company, location, summary, and source link/attribution**.
4. Once the user selects a job, extract the job description into `jd.txt` and run **Workflow A** (`python run.py resume ...`).
5. Mailmint does not depend on Agensi; if no external job tools are available, ask the user to paste the job description or URL text directly.

---

## 4. Security & Privacy Rules (Non-Negotiable)

- **Never** read, print, or ask the user to paste `.env`, `GMAIL_APP_PASSWORD`, or Google account passwords into chat.
- **Never** upload or transmit personal `profile.yaml`, `projects.yaml`, `applications.xlsx`, `people.csv`, `sent_log.csv`, or generated PDFs to external services.
- **Never** modify `Mailmint` application logic, LaTeX templates, or config schemas to work around a missing input — ask the user instead.
