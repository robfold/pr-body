# Evidence

## Ranking

1. **Screenshot or recording**, when the change is visible and the environment can show it.
2. **Execution output:** a test that fails before and passes after, console output, a real response.
3. **Static checks:** type check, lint, build, presubmit. They show the code builds and follows the rules, not that it works. Automated checks spare the reviewer mechanical work; they do not replace proof of behaviour.
4. **Reasoning only.** This is not evidence. Put it under Not verified.

## Rules

- Name the exact command and where it ran: local machine, CI job, staging.
- Paste the output trimmed to the lines that prove the point. Keep the pass or fail line and the counts.
- A tool's success message ("Installed", "Deployed", "Merged") is a claim. Prove it by reading the result where it lands: the folder each runtime reads, the live version, the merged commit.
- Passing tests are evidence only for what they cover. Say what they do not cover under Not verified.
- If you have no run output, the Evidence section says "No run output". Never fill it with what you expect to happen.
- Redact secrets, tokens, and private data before pasting.
