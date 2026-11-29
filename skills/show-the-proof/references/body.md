# The body

## Template

```markdown
<first line: type of change and what it does>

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

Keep the section names. If the repository has its own template, put these sections inside it rather than beside it.

## The first line

- Name the type and the effect: "Fix: retry stops after three failed attempts", "Rollback: restore the CSV importer from 1.4".
- The first line is what people see in mail subjects, history views, and code search. Treat it as the summary of the whole change.
- "Bug fix", "Updates", "WIP", and "Address comments" are not first lines.

## The summary

- Say what changes and why in one or two sentences. Skip "This PR ...".
- If the change makes several related modifications, list them, and keep the list on one message.
- If a design decision was already made elsewhere, link that record. The PR is not the place to reopen it.

## The body is the record

- Someone will open this body months later from a blame view while chasing a bug. Write for that reader: what changed and why, not how long it took.
- When review settles a new decision, update the body, or add a comment in the code. Do not leave the decision only in a comment thread.
- If a reviewer has to ask why the code does something, the answer belongs in the code or the body, not only in the reply.
