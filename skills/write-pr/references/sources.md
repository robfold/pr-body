# Sources

## Practice

The rules were set while an agent wrote the pull requests for a batch of skill repositories: publishing new repos, updating a website list, and changing a private install tool.

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| A success line is a claim | An installer printed "Installed 9 skills" but copied them into one profile folder only; the other agents could not see them. The success line was not proof. Only checking each runtime folder showed the gap. |
| Prove it where it lands | Before a release, the deploy tool printed "Deployed". The accepted proof was the live version check: the deploy message matched the merge commit. |
| Passing tests are evidence only for what they cover | Two subagents added private names, split into string fragments, to a public repository's leak test. The test suite passed. A review before publishing caught it. |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| No run, no claim | A reviewer cannot check a sentence that points to no output. |
| The one-way door goes first | A reviewer reads the top and skims the rest; an undo-proof step must be where it gets read. |
| Name consumers, not levels | "Medium" cannot be checked. A named page or service can. |
| Draft only | Creating, approving, and merging a PR are outward-facing acts; the user decides them. |

## Reading

These sections were read on O'Reilly Learning for this skill. The book is about code review among human engineers at one company. Applying it to PR bodies written by coding agents is this skill's own reading; the authors do not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Titus Winters, Tom Manshreck, Hyrum Wright, *Software Engineering at Google* (O'Reilly, 2020) | Chapter 9, "Code Review" (written by Tom Manshreck and Caitlin Sadowski): Code Is a Liability; Write Small Changes; Write Good Change Descriptions; Automate Where Possible; Types of Code Reviews; Bug Fixes and Rollbacks; Psychological and Cultural Benefits. | The first line names the type of change and serves as the summary in history and search; "Bug fix" alone is not a description; related modifications go in a list; the description is the historical record and is updated when review reaches a new decision (step 2, [body.md](body.md)). A change focuses on one issue, with about 200 lines as a signal to split (step 1, [change-types.md](change-types.md)). Each type of change asks for its own proof: tests for behaviour changes, benchmarks for optimisations, a bug fix with only the bug and its test (change-types.md). Others depend on new code quickly, so a rollback can break them (blast radius in [danger.md](danger.md)). Presubmit checks spare the reviewer mechanical work (rank 3 in [evidence.md](evidence.md)). The moment before sending is the time to read the change through (step 7). A code review is not the place to reopen a design decision ([body.md](body.md)). |

## Upstream

- Matt Pocock, [`pr`](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr) in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT, `bbadaa6`). Kept: the Summary, Evidence, and Merge Danger structure, and the one-way and two-way door call. Changed: a Not verified section, an evidence ranking, change types with their proof, the first-line rule, and the read-back with claim labels. The text is new.
- Dex Horthy (HumanLayer), [`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md), credited by the upstream `pr` skill: the menu of visuals and the rule to put each visual next to the sentence it supports ([visuals.md](visuals.md)). The examples here are new.
- The one-way and two-way door framing comes from Jeff Bezos's 2015 letter to Amazon shareholders.

## Related skills

- [bug-diagnosis](https://github.com/robfold/bug-diagnosis): builds the red-then-green test that a bug-fix PR shows as its evidence.
- [solo-agent-guards](https://github.com/robfold/solo-agent-guards): proves a test catches the bug before anyone says "done".
- [decision-questionnaire](https://github.com/robfold/decision-questionnaire): when a PR waits on a decision only one person can make.
