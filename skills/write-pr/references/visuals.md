# Visuals for the Summary

Pick the view that answers the reviewer's first question: what changed, and where. Put each visual next to the one sentence it supports. Keep only the names, files, and states that matter for this change. Use one visual; use two only when the change has two separate points.

## Menu

| The change is mostly about | Use |
|---|---|
| Logic or an algorithm | Pseudocode |
| Who calls whom at runtime | Call tree |
| UI structure, state, module boundaries | Component tree |
| Which file owns what, a broad refactor | Shallow file tree |
| Messages between parts over time | Mermaid sequence diagram |
| What changed inside a shape that already exists | `diff` sketch of that shape |
| A new block the reviewer needs to see whole | The full block |

## Examples

Pseudocode for logic:

```text
on(retry)
  if attempts >= 3
    mark job failed
    stop
  wait backoff(attempts)
  run job again
```

Call tree for runtime flow:

```text
importInvoices
  readCsv
  validateRows
    rejectDuplicates
  saveBatch
```

Component tree with the boundaries that matter:

```text
<InvoicePage>          (app/routes/invoice)
  useInvoice()
  <InvoiceHeader>
    <ExportButton>     (shared ui package)
```

Shallow file tree for ownership:

```text
src/
├── import/      # reads and validates files
├── billing/     # owns invoice state
└── api/         # talks to the payment provider
```

Mermaid for interaction:

```mermaid
sequenceDiagram
    participant User
    participant Web
    participant Worker
    User->>Web: upload CSV
    Web->>Worker: enqueue import
    Worker-->>Web: progress events
```

## Diff sketches

Use a `diff` when the shape already exists and the point is what moved. Match the sketch to the topic, not to the source file.

Control flow:

```diff
 on(retry)
-  run job again
+  if attempts >= 3
+    mark job failed
+    stop
+  wait backoff(attempts)
+  run job again
```

Call tree:

```diff
 importInvoices
   readCsv
   validateRows
+    rejectDuplicates
   saveBatch
+  notifyOwner
```

File layout:

```diff
 src/
 ├── import/
+│   └── duplicates.ts   # detects repeated rows
-└── api.ts
+└── api/
+    ├── client.ts
+    └── webhooks.ts
```

## When to show the whole block

Show the full code block when most of it is new, when cutting context would hide order or ownership, or when the reviewer needs the exact target shape to copy.

## Do not

- Do not paste the real diff. The reviewer has it one tab away.
- Do not draw every file touched. Draw the ones that carry the point.
- Do not add a diagram to look thorough. No visual beats a wrong one.
