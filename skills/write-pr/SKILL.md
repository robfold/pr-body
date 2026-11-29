---
name: write-pr
description: Use when writing or updating a pull request or merge request body, PR description, or MR summary, so a reviewer sees the change, real proof that it works, what was not verified, and how dangerous the merge is. Korean triggers "PR 본문 써", "PR 설명 써줘", "MR 본문 정리해", "리뷰어가 보기 쉽게 PR 써". Not for reviewing code or writing commit messages.
---

# Write PR

## Core principle

A PR body is evidence for a reviewer, not a story about your work. Show the change, prove it works, say what you did not check, and call the danger of merging it.

## Workflow

Follow **Read → Picture → Prove → Gap → Danger → Check**:

1. **Read:** Read the diff against the merge base (`git diff <base>...HEAD`), the linked issue or spec, and the repository's PR template. If a template exists, fill it and fit these sections inside it.
2. **Picture:** Pick the smallest visual that makes the key change clear. Use the menu in [references/visuals.md](references/visuals.md). One visual is usually enough. Never paste the whole diff.
3. **Prove:** Show before and after. Paste real output from commands you ran: test runs, console output, HTTP responses, screenshots. Name the exact command.
4. **Gap:** List what you did not verify and why: platforms not tried, suites skipped, manual steps not done, flaky runs.
5. **Danger:** Call the door and the blast radius.
6. **Check:** Re-read the body against the diff. Every claim must point to a diff line or an output block. Delete claims that point to nothing.

## Template

```markdown
## Summary

<one or two sentences>

<smallest visual>

## Evidence

**Before:** <failing test, error output, screenshot>
**After:** <passing test, correct output, screenshot>
Command: `<exact command>`

## Not verified

- <what was not checked, and why>

## Merge danger

**Door:** one-way | two-way: <why>
**Blast radius:** <who or what breaks if this is wrong>
```

Skip preambles such as "This PR...". Keep prose short. Use the project's own terms from its glossary, code names, and docs. Do not coin synonyms.

## Evidence ranking

1. **Screenshot or recording**, when the change is visible and the environment can show it.
2. **Execution output:** a test that fails before and passes after, console output, a real response.
3. **Static checks:** type check, lint, build. These say the code compiles, not that it works.
4. **Reasoning only.** This is not evidence. Put it under "Not verified".

If you have no run output, the Evidence section says "No run output" and the gap goes to "Not verified". Never fill Evidence with what you expect to happen.

## Merge danger

- **Two-way door:** reverting the merge restores the old state and nothing is lost. Pure code changes, flagged features, additive endpoints.
- **One-way door:** reverting does not undo it. Data migrations that drop or rewrite rows, deleted files that others read, published packages, sent messages, removed public APIs, rotated secrets.
- **Blast radius:** name concrete consumers: pages, services, users, environments. Write "checkout page on mobile Safari", not "medium".

If a PR mixes both doors, say so first, and suggest splitting the one-way part out.

## Guardrails

- Never claim a check that was not run. "CI will verify" and "should work" are not evidence.
- Do not invent ticket numbers, metrics, reviewers, approvals, or test counts.
- Do not hide a one-way door in the middle of the body. Put it at the top of Merge danger.
- Do not paste secrets, tokens, or private data into evidence. Redact them.
- Draft the body. Create, edit, approve, or merge the PR only when the user asks.
