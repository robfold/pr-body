# Merge danger

## Doors

- **Two-way door:** reverting the merge restores the old state, and nothing is lost. Pure code changes, flagged features, additive endpoints.
- **One-way door:** reverting does not undo it. Data migrations that drop or rewrite rows, deleted files that others read, published packages, sent messages, removed public APIs, rotated secrets.

Write the door with its reason: "One-way: the migration drops the `legacy_status` column."

## Blast radius

- Name concrete consumers: pages, services, users, environments. "Checkout page on mobile Safari", not "medium".
- Count what will build on the change. Others start depending on merged code quickly, and a later revert can break them. A change that others will soon depend on has a larger radius than its diff.
- If you cannot name the consumers, say so under Not verified.

## Mixed doors

If one PR holds both doors, say so first, at the top of Merge danger. Suggest splitting the one-way part into its own PR, so it can be reviewed and timed on its own.
