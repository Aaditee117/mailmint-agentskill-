# Mailmint Natural-Language Workflows

Follow these workflows when mapping user requests to Mailmint CLI commands.

---

## Workflow A: Generate a Tailored Resume

**Trigger examples:**
- *"Generate a tailored resume for a Data Engineer position at ABC Technologies."*
- *"Build my resume for this job posting..."*

**Steps:**
1. Check for **job description**, **company name**, and **role title**. Ask for any missing required item. Also capture **job ID** and **apply link** if provided.
2. Write the job description to a temporary file (e.g., `jd.txt` in the Mailmint directory or a scratch file) and extract relevant technical skills as comma-separated keywords.
3. Execute:
   ```bash
   python run.py resume --company "<Company>" --role "<Role>" --keywords "<skills>" --jd-file jd.txt
   ```
   Add `--job-id "<ID>"` and `--apply-link "<URL>"` if available.
4. Validate output:
   - Confirm exit code `0` (`Pages : 1`).
   - Verify the `.pdf` and `.tex` files exist at the printed paths.
   - Check the `Tracker :` line to confirm `applications.xlsx` was updated (warn the user if Excel had the file locked).
5. Present the PDF/TeX paths, selected experience/projects/certs, ATS keyword match ratio, missing keywords, and Drive sync status. Clean up temporary `jd.txt` if appropriate.

---

## Workflow B: Add Referral Contacts

**Trigger examples:**
- *"Add referral contacts for ABC Technologies."*
- *"Find referral contacts for this company and prepare them for outreach."*

**Steps:**
1. Collect **company name**, **email domain** (if known), **role**, **job ID** (optional), and **contact names** (pasted LinkedIn results or list of names).
2. Also ask if the user has a **confirmed sample email** (`"Full Name|addr@domain.com"`).
3. Save the raw names to a temporary file (e.g., `names_tmp.txt`) and run `add` **without** `--yes` first or inspect the parsed output, OR run:
   - If running non-interactively in an agent shell, first show the user the parsed/cleaned contact list and ask for confirmation before running with `--yes`:
   ```bash
   python run.py add --company "<Company>" --domain <domain> --role "<Role>" --job-id "<ID>" --names-file names_tmp.txt --yes
   ```
4. Confirm the contacts were appended to `people.csv`.

---

## Workflow C: Discover Email Patterns

**Trigger examples:**
- *"Discover email patterns for ABC Technologies."*
- *"What email format does ABC Technologies use?"*

**Steps:**
1. Identify the company name.
2. Check if a confirmed sample email exists in `people.csv` or from the user.
3. Run:
   ```bash
   python run.py discover --company "<Company>"
   ```
4. Present the resolved domain, MX mail provider, and pattern confidence.
5. **Crucial accuracy rule:** Clearly distinguish between **confirmed patterns** (derived from a real sample email) and **estimated patterns** (sector priors / base rates). Never state that a guessed mailbox is verified.

---

## Workflow D: Preview Referral Emails

**Trigger examples:**
- *"Preview referral emails for ABC Technologies."*
- *"Show me what the emails will look like before sending."*

**Steps:**
1. Identify the company.
2. Run:
   ```bash
   python run.py preview --company "<Company>" --bodies 10
   ```
   (Pass `--resume "<path>"` if attaching a specific tailored PDF.)
3. Display every recipient address, subject line, attachment, and message body.
4. Offer to adjust custom `subject`/`body` or template if the user wants changes.
5. **Never send emails during preview.**

---

## Workflow E: Send Referral Emails

**Trigger examples:**
- *"Send the referral emails for ABC Technologies."*

**Steps:**
1. **Run `preview` first** (Workflow D) and display all recipients, email addresses (clearly marking guessed vs. confirmed), subjects, attachments, and complete bodies.
2. Explicitly warn the user that the next step will **send real emails** from their Gmail account.
3. Ask for **explicit confirmation** before proceeding.
   - Do not send automatically.
   - Do not send to guessed addresses without explicit approval.
   - Do not bypass `max_per_day`, `max_per_run`, or `sent_log.csv` deduplication.
4. After explicit approval, run:
   ```bash
   python run.py send --company "<Company>" --live --yes
   ```
5. Report exact sent/skipped/error counts from the output.

---

## Workflow F: Reconcile Bounces and Replies

**Trigger examples:**
- *"Check whether my referral emails bounced or received replies."*

**Steps:**
1. Run:
   ```bash
   python run.py reconcile
   ```
2. Summarize counts and contacts for: **attempted**, **bounced**, **delivered**, **auto-replied**, and **human-replied**.
3. Remind the user that **no bounce does not prove delivery or reading** (corporate spam filters can quarantine silently).
4. If bounces occurred, offer to preview retries (`python run.py preview --retry-bounced`).

---

## Workflow G: Application Status

**Trigger examples:**
- *"Show me my application progress."*
- *"How many emails have I sent today?"*

**Steps:**
1. Run:
   ```bash
   python run.py status
   ```
   (Or with `--company "<Company>"` if scoped.)
2. Summarize the outreach funnel, learned company patterns, and remaining daily send quota.

---

## Workflow H: Web Interface

**Trigger examples:**
- *"Open the Mailmint UI."* / *"How do I use the web interface?"*

**Steps:**
1. Provide the launch command:
   ```bash
   python run.py ui
   ```
   (Or double-click `start_ui.bat` on Windows.)
2. Explain it opens `http://127.0.0.1:5000` locally with tabs for Setup Wizard, Job Posting Auto-fill, Tailored Resume PDF preview, Applications Tracker, People, and Preview/Send.

---

## Workflow I: Optional Job Discovery (Agensi External Tools)

**Trigger examples:**
- *"Find Data Engineer jobs in Seattle and generate a tailored resume for the best match."*

**Steps:**
1. Check which external job-search tools (e.g., **Google Jobs**, **Y Combinator**, **Indeed**, **company info**) are actually available in the current agent session.
2. Verify tool pricing/free-tier status. **Never invoke a paid API/tool without explicit user approval.**
3. Present discovered jobs with title, company, location, link, and **explicit source attribution** (e.g., "Source: Google Jobs").
4. Let the user pick a job.
5. Extract the job description into `jd.txt` and invoke **Workflow A** (`python run.py resume ...`).
6. If no external job tools are connected, inform the user and ask them to paste the job description directly.
