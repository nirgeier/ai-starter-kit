# Lab 1 — Work foundations: Claude Code, project structure, Skills and Agents

**Time:** 5 hours · 2 h instruction + 3 h hands-on
**Deliverable:** project instructions, path-scoped rules, three Skills and two
development Agents, with evidence that they are discovered and used.

## Before you change anything

1. Open the repository and record the Claude Code version, the workspace root
   and which `.claude` files already exist (`.claude/settings.json`,
   `.claude/rules/api.md`).
2. Read `CLAUDE.md`, `README.md` and one test file. Run `pytest` and `GET /health`
   so you know the baseline.

## Tasks

1. **Project instructions.** Extend `CLAUDE.md` with three conventions that can
   be checked, for example: handlers live in `src/support_assistant/api/`,
   provider calls live behind `ModelProvider`, and every input boundary has a
   test. Verify the conventions are discovered in a new session without
   repeating them in the prompt.
2. **Path-scoped rule.** Keep `.claude/rules/api.md` scoped to
   `src/support_assistant/api/**/*.py`. Prove that it applies to the API path and
   not to a documentation file.
3. **Skills.** Add three skills under `.claude/skills/`:
   - `api-contract` — input, output, errors and a contract checklist;
   - `test-plan` — positive, negative and edge cases for a change;
   - `change-flow` — the evidence loop: task, files, plan, diff, run, review.
   Each skill needs a `SKILL.md` with a trigger, an input/output contract and one
   small reference or script.
4. **Agents.** Add two development agents under `.claude/agents/`:
   - `contract-reader` — reads a contract and returns facts only;
   - `test-planner` — proposes tests without editing production code.
   Give each agent the smallest tool set it needs. Optionally add a forked
   subagent for an isolated check.
5. **Evidence.** In a fresh session, ask for a small change without restating the
   instructions, then capture: the files that were read, the skill or agent that
   ran, the diff, and the command output.

## Acceptance

- The file map shows scope, role and Git policy for each file.
- Skills are actually discovered and triggered, not just written.
- A rule fires on a matching path and not on another path.
- Missing input stops the agent instead of producing invented facts.
- Agent tools match the stated limits.
