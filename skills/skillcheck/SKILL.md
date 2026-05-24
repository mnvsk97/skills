---
name: skillcheck
description: Use this skill when reviewing, validating, hardening, or preparing agent skills for release; when the user asks to run skillcheck; or when CI/CD needs to verify a skills repository.
---

# Skillcheck

## Use When

- The user asks to review, validate, harden, publish, or release an agent skill.
- The user says `skillcheck`, `run skillcheck`, or asks whether a skills repo is ready.
- CI/CD needs a repeatable quality gate for a skills repository.

## Workflow

1. Identify every real `SKILL.md` and separate active, draft, personal, and deprecated skills.
2. Check frontmatter:
   - `name` exists and matches the folder name.
   - `description` names concrete trigger language.
   - Description does not over-trigger broad unrelated work.
3. Check the skill body:
   - It tells the agent when to use the skill.
   - It gives a short operating workflow.
   - It names verification or expected output.
   - Detailed examples, schemas, or long references are moved out of the main body when they would bloat context.
4. Check repository wiring:
   - Active skills live under the installable skills path.
   - Draft or personal skills stay out of install manifests.
   - `registry.yaml`, bucket README files, and plugin manifests agree.
   - CI runs the same check a human would run locally.
5. Report findings in priority order, then list the exact files that need edits.

## Release Criteria

An active skill is ready when:

- It can trigger from natural user language and explicit invocation.
- It has one clear job.
- It gives the agent enough procedure to act without asking avoidable setup questions.
- It includes a verification path.
- It passes repository validation.

## CI/CD Output

For CI, fail on structural problems:

- Missing or mismatched frontmatter.
- Registry entries without folders, or folders without registry entries.
- Active skills outside the installable path.
- Draft skills inside the installable path.
- Bucket README entries missing active skills.
- Plugin manifests that do not expose the installable skills root.

For human review, include warnings for quality issues that need judgment, such as vague trigger language or overloaded workflows.
