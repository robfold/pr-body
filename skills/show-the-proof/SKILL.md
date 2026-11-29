---
name: show-the-proof
description: Write or update a pull request or merge request body that a reviewer can check, with the smallest picture of the change, proof from commands that ran, what was not verified, and how hard the merge is to undo. Use when writing a PR description, MR summary, or PR body, or when a body says "all tests pass" with nothing behind it. Korean triggers "PR 본문 써", "PR 설명 써줘", "MR 본문 정리해", "리뷰어가 보기 쉽게 PR 써". Not for reviewing code or writing commit messages; to prove a bug fix before its PR, use make-it-fail.
---

# Show the Proof

A PR body is evidence for one reviewer. It shows the change, proves it with output from commands that ran, says what nobody checked, and calls how hard the merge is to undo.

PR bodies written without this skill fail in three ways:

- **Effort stands in for proof.** The body says "all tests pass" or "deployed" with no run behind it. A tool's own success line is a claim too.
- **The danger hides in the middle.** A data migration or a published package sits in paragraph four of a routine change, and the reviewer approves the routine part.
- **Gaps stay silent.** Nobody writes down what was not checked, so the reviewer assumes it was.

## Steps

### 1. Read the change

Read the diff against the merge base (`git diff <base>...HEAD`), the linked issue or spec, and the repository's PR template. If a template exists, fill it and fit these sections inside it. Name the **change type** (new code, behaviour change, bug fix, rollback, refactor) with [change-types.md](references/change-types.md). If the diff carries more than one issue, say so and suggest a split before you write.

### 2. Write the first line

The first line names the type of change and what it does. It becomes the subject line in mail, history, and search, so "Bug fix" alone says nothing. Read [body.md](references/body.md) for the template and the summary.

### 3. Draw the smallest picture

Pick one view that answers the reviewer's first question: what changed, and where. Read [visuals.md](references/visuals.md). Never paste the diff.

### 4. Prove it

Paste **before** and **after** from commands you ran, and name each command. Rank the proof with [evidence.md](references/evidence.md). With no run output, write "No run output" and move the claim to step 5.

### 5. Name what was not verified

List what you did not check and why: platforms not tried, suites skipped, manual steps not done, flaky runs, and checks that passed but do not cover the risk.

### 6. Call the merge danger

Say whether the merge is a **one-way door** or a **two-way door**, and name the **blast radius**: the pages, services, users, or environments that break if it is wrong. Read [danger.md](references/danger.md). If both doors are in one PR, say so first and suggest splitting the one-way part out.

### 7. Check the body and read it back

Re-read the body against the diff before you send it. Mark each claim **confirmed** (it points to a diff line or an output block), **inferred** (it follows from confirmed claims; say which), or **unknown** (move it to Not verified). Delete claims that point to nothing. Show the body to the user. When review settles a new decision, update the body.

## Rules that hold at every size

- **No run, no claim.** "CI will verify" and "should work" are not evidence.
- **A success line is a claim.** Check the result where it lands: the folder, the live version, the page.
- **One change, one issue.** A mixed change gets a split suggestion, not a longer body.
- **The one-way door goes first.** Never bury it under routine changes.
- **Name consumers, not levels.** Write "checkout page on mobile Safari", not "medium".
- **Use the project's words.** Take names from its code, docs, and glossary; do not coin synonyms.
- **Redact.** No secrets, tokens, or private data in evidence.
- **Draft only.** Create, edit, approve, or merge the PR only when the user asks.

## Sources

[sources.md](references/sources.md) says where each rule came from and what this skill borrows from published work.
