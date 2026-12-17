# Skills Log — Teaching Repository

## How to use this log

This file tracks every Hermes skill built for or used by the teaching repository
(`aamirmabs/teach`). It is NOT a copy of the skills — the canonical versions live
in `~/.hermes/skills/`. This log exists so that:

1. A future agent picking up this project can discover which skills exist.
2. If a skill is retired by Hermes (after long inactivity), this log provides
   enough context to recreate it.
3. The relationship between skills and repo files is documented.

### Reading order for a new agent

1. Read this file (`SKILLS_LOG.md`) to discover available skills.
2. For each skill you need, load it with `skill_view(name='<skill-name>')`.
3. If the skill is missing from `~/.hermes/skills/`, recreate it from the
   description, purpose, and usage notes below, then register with `skill_manage`.
4. Check the `related_skills` field — skills often depend on each other.
5. Check the `related_repo_files` field — skills often depend on specific files
   in the repo (scripts, templates, manifests).

### How skills are discovered by Hermes

Hermes loads skills from `~/.hermes/skills/` at session start. The skill index
shows name + description (max 60 chars). Use `skill_view(name)` to load full
content. If a skill has been retired (not used in a long time), it may not
appear in the index — check this log and recreate it.

### Skill status definitions

- **Active** — currently used in this project.
- **Retired** — no longer in use, but documented here for reference.
- **Candidate** — identified as useful but not yet created.

---

## Active skills

### teaching-repo-workflow

- **Hermes path:** `~/.hermes/skills/software-development/teaching-repo-workflow/SKILL.md`
- **Version:** 1.3.0
- **What it does:** Working knowledge of the `aamirmabs/teach` repo — branch strategy,
  content rules, Marp deck conventions, PDF export, release zip building, starter
  folder README pattern, assessment document structure, GAI guidance, solutions
  explained documents, DOCX generation with code fonts, content consistency system,
  and extensive pitfalls list.
- **Why it's needed:** The repo has complex conventions (branching, content rules,
  file naming, slide capacity, assessment structure) that must be followed
  consistently. Without this skill, an agent would need to rediscover all
  conventions from scratch.
- **How to use:** Load with `skill_view(name='teaching-repo-workflow')` at the start
  of any session working on the teaching repo. It is the primary reference for all
  repo operations.
- **Pipeline role:** Foundation skill — loaded first, before any other teaching skill.
  All other teaching skills build on conventions defined here.
- **Related repo files:**
  - `AGENTS.md` (on soul branch) — agent instructions
  - `content-rules/PEDAGOGY.md` — pedagogy rules
  - `content-rules/CONTENT-WRITING.md` — content writing rules
  - `content-rules/SLIDE-CAPACITY.md` — slide capacity rules
  - `content-rules/CURRICULUM-DESIGN-FRAMEWORK.md` — curriculum design
  - `tools/measure/` — slide capacity measurement tools
  - `tools/docx-tools/` — DOCX conversion tools
  - `tools/content-manifest/` — content consistency tools
- **Related skills:** teaching-content-consistency
- **Last verified:** 2026-12-17

### teaching-content-consistency

- **Hermes path:** `~/.hermes/skills/teaching-content-consistency/SKILL.md`
- **Version:** 1.0.0
- **What it does:** Prevents missing-file errors, stale derived files, and orphaned
  references across module content. Tracks relationships between source files,
  derived files, zip packages, and cross-references via a YAML manifest.
- **Why it's needed:** Content is duplicated across multiple files (MD, DOCX, zips,
  CSVs). Without tracking, edits in one place don't propagate to others, leading to
  missing files in zips, stale DOCXs, and orphaned references.
- **How to use:**
  1. Copy `CONTENT_MANIFEST_TEMPLATE.yaml` to `<module_root>/CONTENT_MANIFEST.yaml`.
  2. Edit paths to match your module's structure.
  3. Run `python tools/content-manifest/verify_content.py --manifest <path> --base <root>`.
  4. Fix errors, then commit. Pre-commit hook auto-runs verification.
- **Pipeline role:** Quality gate — runs before every commit and release. Catches
  inconsistencies that would otherwise reach students.
- **Related repo files:**
  - `tools/content-manifest/verify_content.py` — generic verification script
  - `tools/content-manifest/CONTENT_MANIFEST_TEMPLATE.yaml` — template for new modules
  - `tools/content-manifest/PROTOCOL.md` — pre-release checklist
  - `.githooks/pre-commit` — auto-runs verification
  - `<module_root>/CONTENT_MANIFEST.yaml` — module-specific manifest
- **Related skills:** teaching-repo-workflow
- **Last verified:** 2026-12-17

---

## Candidate skills (identified but not yet created)

### teaching-data-cleaning-patterns
- **Status:** Candidate
- **What it would do:** Reusable patterns for cleaning messy CSV data in Python —
  standardising station names, parsing durations/ratings, removing duplicates,
  handling missing values. Based on the CityRide assignment (DAT7417 Part 2).
- **Why it's needed:** Data cleaning is a recurring task across modules. The
  CityRide cleaning logic (standardise_station, parse_duration, parse_rating, etc.)
  is a proven pattern that could be reused.
- **Related repo files:**
  - `university/DAT7417-.../assignments/A001_Part2_Starter/cityride_tools.py`
  - `university/DAT7417-.../assignments/_staff/cityride_tools_reference.py`

### teaching-assessment-brief-builder
- **Status:** Candidate
- **What it would do:** Step-by-step process for building assessment brief DOCXs
  from templates — restructuring sections, adding GAI tables, scaling marking
  criteria, adding depth tasks grounded in syllabus.
- **Why it's needed:** Assessment briefs follow a specific template structure and
  require careful editing (python-docx, anchor paragraphs, bottom-to-top insertion).
  A skill would capture the proven workflow.
- **Related repo files:**
  - `tools/docx-tools/deepen.py`
  - `tools/docx-tools/fix_docx.py`
  - `tools/docx-tools/md_to_docx.py`

---

## Retired skills

None yet. When a skill is retired, move it here with the date and reason.

---

## How to recreate a retired skill

1. Find the skill entry in this log.
2. Read the "What it does", "Why it's needed", and "How to use" sections.
3. Check the "Related repo files" — they may still exist and provide implementation details.
4. Check `~/.hermes/skills/` for any remnants (partial files, references in other skills).
5. Recreate using `skill_manage(action='create', ...)` with the information above.
6. Update this log to mark the skill as Active again.

---

## Maintenance

- **When creating a new skill:** Add an entry here with all fields filled.
- **When retiring a skill:** Move it to the "Retired skills" section with date and reason.
- **When modifying a skill:** Update the version number and "Last verified" date.
- **Review frequency:** At the start of each new module (check if any skills need updating).
- **Owner:** Aamir (module lead).