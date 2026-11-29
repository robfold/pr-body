# PR Body

Write pull request bodies a reviewer can trust: the smallest picture of the change, real before-and-after evidence, what was not verified, and a merge-danger call.

PR Body is an agent skill, `write-pr`, for Claude Code, Codex, and other coding agents. It stops the agent from writing a summary of its own effort and asks for proof instead. Every claim in the body points to a diff line or to output from a command that actually ran.

English | [한국어](README.ko.md)

## What it prevents

- "All tests pass" with no test run behind it.
- A wall of prose that retells the diff line by line.
- A data migration that cannot be undone, buried in the middle of a routine PR.
- Risk written as "low" or "medium" with no named consumer.
- Silence about what nobody checked.

## What you get

| Feature | Advantage | Benefit |
|---|---|---|
| Smallest visual | Pseudocode, call tree, component tree, file tree, Mermaid, or a diff sketch | The reviewer sees the shape of the change in seconds |
| Before-and-after evidence | Real output from named commands, ranked by strength | Review starts from proof, not trust |
| Not verified section | States what was skipped and why | Gaps are visible before the merge, not after |
| Merge danger | One-way or two-way door, plus a concrete blast radius | Risky merges get the attention they need |

## Workflow

The skill follows **Read → Picture → Prove → Gap → Danger → Check**:

1. Read the diff against the merge base, the linked issue, and any PR template.
2. Pick the smallest visual that makes the key change clear.
3. Paste real before-and-after output and name the command.
4. List what was not verified.
5. Call the door and name the blast radius.
6. Re-read the body against the diff and delete claims that point to nothing.

## Install

```sh
npx skills add robfold/pr-body
```

Or clone the repository and copy `skills/write-pr` into your user skills directory:

```sh
git clone https://github.com/robfold/pr-body.git
cd pr-body
mkdir -p ~/.agents/skills
cp -R skills/write-pr ~/.agents/skills/
```

## Use

The agent reaches for the skill when it writes a PR body. You can also call it directly:

```text
$write-pr Write the PR body for this branch. Use only output from commands you ran, and say what you did not verify.
```

## Boundaries

- No code review. It describes and proves a change; it does not judge the code.
- No PR creation, approval, or merge unless you ask.
- No invented test counts, metrics, tickets, or approvals.
- No fixed visual. It picks one only when it helps.

## Sources

- Matt Pocock, [`pr`](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr) in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT): the Summary, Evidence, and Merge Danger structure. Redesigned here; the text is new.
- Dex Horthy (HumanLayer), [`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md): the menu of visuals and the rule to place each visual next to the text it supports. Credited by the upstream `pr` skill; the examples here are new.
- The one-way and two-way door framing comes from Jeff Bezos's 2015 letter to Amazon shareholders.

## License

MIT. Copyright (c) 2026 Matt Pocock, Copyright (c) 2026 Rob.
