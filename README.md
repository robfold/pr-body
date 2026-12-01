# show-the-proof

English · [한국어](README.ko.md)

Formerly `pr-body`.

Write pull request bodies a reviewer can trust. The `show-the-proof` skill gives the reviewer the smallest picture of the change, proof from commands that actually ran, what nobody checked, and how hard the merge is to undo.

- **Proof, not effort.** Every claim points to a diff line or to output from a named command. "All tests pass" with no run behind it does not get written.
- **A success line is a claim.** "Installed", "Deployed", and "Merged" are checked where the result lands: the folder, the live version, the merged commit.
- **The first line does work.** It names the type of change and what it does, because it becomes the subject line in mail, history, and search.
- **Gaps are written down.** A Not verified section says what was skipped and why, before the merge instead of after.
- **The danger is called.** One-way or two-way door, plus a blast radius that names pages, services, or users, never "medium".
- **One change, one issue.** A mixed diff gets a split suggestion, not a longer body.

## Shape

```
Read the change → First line → Smallest picture → Proof → Not verified → Merge danger → Check and read back
```

| Reference | Settles |
|---|---|
| [body.md](skills/show-the-proof/references/body.md) | The template, the first line, the summary, the body as the record |
| [change-types.md](skills/show-the-proof/references/change-types.md) | New code, behaviour change, bug fix, rollback, refactor: the proof each one needs; split signals |
| [visuals.md](skills/show-the-proof/references/visuals.md) | The menu of small visuals and when to show a whole block |
| [evidence.md](skills/show-the-proof/references/evidence.md) | The evidence ranking and the rules for pasting output |
| [danger.md](skills/show-the-proof/references/danger.md) | One-way and two-way doors, blast radius, mixed doors |

The Korean text of the skill is in [SKILL.ko.md](skills/show-the-proof/SKILL.ko.md). The agent reads [SKILL.md](skills/show-the-proof/SKILL.md).

## Install

Claude Code:

```
/plugin marketplace add robfold/show-the-proof
/plugin install show-the-proof@show-the-proof
```

Other agents, with the [skills CLI](https://skills.sh):

```
npx skills add robfold/show-the-proof
```

Or copy [`skills/show-the-proof/`](skills/show-the-proof/) into your agent's skills folder (for Claude Code, `~/.claude/skills/`).

## Use

The agent reaches for the skill when it writes a PR or MR body. You can also call it directly:

```text
$show-the-proof Write the PR body for this branch. Use only output from commands you ran, and say what you did not verify.
```

The skill:

1. Reads the diff, the linked issue, and any PR template, and names the change type.
2. Writes the first line, the summary, and one small visual.
3. Pastes before and after output with the exact commands.
4. Lists what was not verified and calls the merge danger.
5. Labels every claim as confirmed, inferred, or unknown, deletes claims that point to nothing, and shows you the body. It creates or merges the PR only when you ask.

## Testing

```sh
python3 -m unittest discover -s tests
```

## Sources

The rules come from writing the pull requests for a batch of skill repositories, checked against one book:

- Titus Winters, Tom Manshreck, Hyrum Wright, *Software Engineering at Google*, Chapter 9 "Code Review"

The structure started from Matt Pocock's `pr` skill in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT), and the menu of visuals from Dex Horthy's `show-me`. The wording is new. [sources.md](skills/show-the-proof/references/sources.md) lists the sections read, which rules came from something that happened, and which were set in advance.

## License

[MIT](LICENSE)
