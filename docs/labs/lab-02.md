# Lab 2 — AI-assisted development

**Time:** 5 hours · 2 h instruction + 3 h hands-on
**Deliverable:** a real change in the starter: reproduced defect, failing test,
minimal fix, regression test, review and documented commit.

Work in a branch with small commits. Read `CLAUDE.md`, the README and one test
before you ask for a change.

## The evidence loop

`task → files → plan → diff → run → review → commit`

A model statement is not evidence. Keep the failing output before the fix and
the passing output after it.

## Tasks

1. **Task in one sentence.** Pick one small defect or improvement in the ticket
   flow and write it as one sentence with an acceptance criterion and exact
   paths. Do not ask for "a refactor of the whole project".
2. **Plan only.** Ask the AI for a short plan; verify each step against the code
   before editing anything.
3. **Characterization tests.** The starter has duplicated ticket formatting in
   `format_ticket_line` and `format_ticket_card`. Add characterization tests
   that pin the current behaviour, then refactor behind them. The tests must pass
   before and after the refactor.
4. **Reproduce the defect.** Ticket creation is supposed to reject a duplicate
   from the same customer with the same normalized title (case and whitespace
   ignored) within 10 minutes. Write a failing test that demonstrates the gap,
   run it and keep the output.
5. **Minimal fix.** Change the smallest amount of code that makes the failing
   test pass. Run the relevant test and then the full suite. Do not mix the fix
   with the refactor.
6. **Regression test.** Add an edge case: different case, extra whitespace, a
   closed ticket, or a report outside the 10-minute window.
7. **Review and document.** Ask for a review across correctness, security,
   performance and tests. Verify every comment against the code, reject
   unfounded ones, write a commit message with what/why/evidence, and update the
   README or a docstring if usage changed.

## Acceptance

- The defect reproduces with one command and the output is saved.
- The new test failed before the fix and passes after it.
- The full suite is green and the diff is focused.
- A human review and a short decision record exist.
