# Change types

Name the type in step 1. Each type asks for different proof.

| Type | What the body must show |
|---|---|
| New code | Why it is needed now (new code is something to maintain), the agreed design or interface it follows, and a test on every public entry point |
| Behaviour change, improvement, or optimisation | The test that changed with the behaviour; for an optimisation, the benchmark before and after |
| Bug fix | Only the bug. The test that fails before the fix and passes after it. Nothing else rides along |
| Rollback | What is reverted, why, and what has come to depend on the reverted change since it landed |
| Refactor or generated change | That behaviour is unchanged (same tests, same output). For a generated change, the tool and command that produced it, so the reviewer judges the output |

## Split signals

- Two types in one diff, such as a fix plus a refactor.
- A bug fix that "also cleans up".
- Far more than about 200 changed lines that a person wrote. This is a signal to look, not a law.
- The summary needs "and" to say what the change does.

When you see one, suggest the split in one line at the top of the body. Then write the body for the diff as it is.
