# Mailmint — AI Agent Skill

**Mailmint** is a local-first job-application and referral-outreach assistant. This skill packages Mailmint for **Agensi.io** and compatible AI agents (**Claude Code**, **Codex**, **Cursor**) so you can operate your entire job-search workflow in natural language while keeping your credentials, resume data, and application history 100% on your own machine.

---

## What Problems Mailmint Solves

- **Tailored Resumes Without Manual LaTeX Editing:** Automatically selects your most relevant projects, experience variant, and certifications for each job description and compiles a one-page, ATS-friendly PDF.
- **Spreadsheet Tracking Without Busywork:** Logs every tailored resume, job ID, apply link, keywords, and JD in `applications.xlsx` while preserving your manual status and notes.
- **Smarter Referral Outreach:** Parses LinkedIn contact lists, discovers corporate mail domains, infers email patterns (and locks them when you have a confirmed sample), previews personalized emails, and sends via Gmail with rate limits and deduplication.
- **Closed-Loop Bounce Learning:** Scans your Gmail inbox over IMAP to detect bounces, auto-replies, and human replies, ruling out failed email patterns for future retries.

---

## Features

1. **Tailored Resume Generation** — One-page ATS-safe LaTeX/PDF (`Tectonic`), skill extraction, objective generation, ATS keyword match check, and optional Google Drive sync.
2. **Application Tracking** — Excel tracker (`applications.xlsx`) with status tracking and history preservation.
3. **Referral Discovery** — Domain & MX lookup, sector-aware email pattern inference, and confirmed-sample pattern locking (`learned_patterns.json`).
4. **Personalized Email Generation** — Template placeholders, per-person overrides, custom one-off compose, and full dry-run previews.
5. **Gmail Integration** — SMTP sending with explicit confirmation, dry-run default, daily/per-run caps, randomized delays, and `sent_log.csv` deduplication.
6. **Bounce & Reply Reconciliation** — IMAP inbox scanning for bounces, OOO auto-replies, and human replies.
7. **Local Web Interface** — Built-in Flask UI (`python run.py ui`) for visual setup, PDF preview, and tracking.
8. **Optional Job Discovery** — When used with Agensi MCP job tools (Google Jobs, Y Combinator, Indeed, company info), agents can discover roles and pass selected JDs straight into Mailmint.

---

## Supported AI Agents

- **Claude Code**
- **OpenAI Codex CLI**
- **Cursor**
- Any agent supporting the open **`SKILL.md` / AgentSkills.io** standard with local shell access.

> **Note on Execution Environment:** Mailmint executes locally (`python run.py ...`). Cloud-only agent sessions without access to your local filesystem or terminal cannot run Mailmint directly.

---

## Installation

### 1. Set Up Mailmint Locally

Clone or open your local Mailmint repository, then install dependencies:

```bash
cd Mailmint
python -m venv .venv
# Windows:
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
# macOS / Linux:
./.venv/bin/python -m pip install -r requirements.txt
```

Install the **Tectonic** LaTeX compiler (`tools/tectonic/tectonic.exe` on Windows, or anywhere on `PATH`) for PDF resume generation.

### 2. Install the Agent Skill

- **Via Agensi.io:** Install the `mailmint` skill from the Agensi marketplace into your connected agent.
- **Manual / Local Install:** Copy the `mailmint/` skill folder into your agent's skills directory:
  - **Claude Code:** `~/.claude/skills/mailmint/` or `.claude/skills/mailmint/`
  - **Cursor:** `.cursor/skills/mailmint/`
  - **Codex:** `~/.codex/skills/mailmint/`

---

## Configuration & Gmail Connection

1. **Run the setup wizard** (creates your personal `resume/profile.yaml`, `resume/projects.yaml`, and `template.txt`):
   ```bash
   python run.py setup
   ```
   *(Or launch `python run.py ui` and use the **Setup / Switch User** wizard.)*
2. **Configure `config.yaml`:** Set `sender.name`, `send.max_per_day`, `send.max_per_run`, `resume.drive_dir` (optional Google Drive folder), and `tracker.path`.
3. **Connect Gmail (local `.env` only):**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` locally and add:
   - `GMAIL_USER=you@gmail.com`
   - `GMAIL_APP_PASSWORD=xxxxxxxxxxxxxxxx` (a 16-character Google **App Password** from <https://myaccount.google.com/apppasswords> with 2-Step Verification enabled).
   - Enable **IMAP** in Gmail settings if you plan to use `reconcile`.

> **Never paste your `.env` contents or Gmail App Password into an AI chat.**

---

## Usage Examples

Ask your AI agent in plain English:

- **Resume:** *"Generate a tailored resume for a Data Engineer position at ABC Technologies. Here is the job description..."*
- **Add Contacts:** *"Add these referral contacts for ABC Technologies (abc.com), role Data Engineer, job ID JR-123."*
- **Discover Patterns:** *"Discover email patterns for ABC Technologies."*
- **Preview Emails:** *"Preview referral emails for ABC Technologies."*
- **Send Emails:** *"Send the referral emails for ABC Technologies."* *(Agent will show full previews and require your explicit confirmation before sending.)*
- **Reconcile:** *"Check whether my referral emails bounced or received replies."*
- **Status:** *"Show me my application progress."*
- **Web UI:** *"How do I open the Mailmint web interface?"*

---

## Optional Job Discovery (Agensi Tools)

If your agent is connected to Agensi MCP job tools (such as **Google Jobs**, **Y Combinator**, **Indeed**, or **company info**):
1. Ask your agent to search for relevant roles.
2. Review the returned listings and source links.
3. Pick a role — your agent extracts the job description and runs `python run.py resume ...`, logging it to `applications.xlsx`.

### External Charges Notice
- **Mailmint itself is 100% free and local** (uses local Python, Tectonic, DNS, and your own Gmail account).
- **External Agensi job-search / scraping MCP tools** (e.g., third-party Indeed or Google Jobs providers) may incur usage fees or require paid credits depending on your Agensi/provider plan. Your agent is instructed to check pricing and ask for your approval before making any paid API calls.

---

## Data Protection & Security

- **Local Credentials:** `.env` is read only by Mailmint locally, masked in tracebacks, and excluded from skill packaging and git.
- **Private Data Stays Local:** `profile.yaml`, `projects.yaml`, `people.csv`, `sent_log.csv`, `learned_patterns.json`, `applications.xlsx`, and generated resumes are git-ignored and never included in the marketplace package.
- **Human-in-the-Loop Sending:** `send` defaults to dry-run. Live sending requires explicit user confirmation after reviewing full email previews.
- **Built-in Safeguards:** Per-day and per-run send caps, single-recipient-per-email enforcement, `sent_log.csv` deduplication, and missing-attachment checks remain active at all times.
