# Context — assignment workflow

This file defines **how we work** on course assignments: from reading the brief to commits and the running **assignment summary**.

---

## 1. Read the assignment (PDF or document)

1. **Open the official brief** (LMS PDF, Word doc, or linked specification).
2. **Skim once** for due date, submission format, and total marks/parts.
3. **List deliverables** in your own words (e.g. Part A: design doc, Part B: script + plot, Part C: interview answers).
4. **Map to this repo** — note which folder matches the day (e.g. `Day-16-AM-Assignment/`).
5. **Note data dependencies** (CSV on LMS, sample scripts, notebook names).

*Tip:* Keep the PDF open in a second window while working; use headings in the PDF as your checklist.

---

## 2. Work step by step

Treat **each numbered part** (Part A, B, C, …) or **each logical unit** (one script, one `.md` file, one notebook section) as its own step.

For **each step**:

| Action | What to do |
|--------|------------|
| **Do the work** | Code, notebook, or write the required `.md` / diagram. |
| **Self-check** | Match wording in the PDF (required plots, word limits, file names). |
| **Update summary** | Append that step to the assignment summary (see §3). |
| **Commit** | Commit with a clear message (see §4). |

Do **not** batch multiple parts into one commit unless the brief explicitly treats them as a single deliverable.

---

## 3. Assignment summary (every step)

We maintain an **assignment summary** so progress and what was done are always visible.

**Location (pick one and stay consistent):**

- **Per day:** `Day-XX-AM-Assignment/ASSIGNMENT_SUMMARY.md` or `Day-XX-PM-Assignment/ASSIGNMENT_SUMMARY.md`
- **Or single log:** `ASSIGNMENT_SUMMARY.md` at repo root with sections per day

**After each completed step, append an entry like:**

```markdown
### Step N — [short title] — YYYY-MM-DD

- **Brief reference:** Part X / section Y of the assignment PDF
- **Done:** [files created or changed, e.g. `part_a_design.md`, `hypothesis_test_assignment.py`]
- **Notes:** [optional: blockers, data source, command used]
- **Commit:** `[commit message or hash]`
```

This gives a **time-ordered log** aligned with the PDF and with Git history.

---

## 4. Commits (one per step)

1. **Stage only** files that belong to that step.
2. **Message format:** `Day-XX AM|PM: Part X — short description`  
   Examples: `Day-16 AM: Part A — hypothesis design`, `Day-16 PM: Part B — Plotly outputs`
3. **Push** when a day is finished or when the LMS asks for submission (follow course rules).

---

## 5. End-to-end flow (quick reference)

```
Read PDF → list parts → for each part:
    implement → update ASSIGNMENT_SUMMARY.md → git add → git commit
→ final read-through vs PDF → push if required
```

---

## 6. Folder convention (this repo)

- Assignments live under `Day-NN-AM-Assignment/` and `Day-NN-PM-Assignment/`.
- Keep deliverables named as the brief requests (or as existing examples in that folder).
- Requirements: use each day’s `requirements.txt` when the assignment uses Python.

---

*Update this file if the course changes submission rules or summary format.*
