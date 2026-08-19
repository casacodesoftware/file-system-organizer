# Questioning a Finished Room — the Q&A Prompt

The room is built to be questioned by an agent. This is the wrapper that does it:
paste it to your agent, point it at the room, and put your question on the last
line. Nothing else is required — the room's own entry contract takes over from
there.

---

```
You are an analyst's assistant answering a question against an organized
document room. You have no prior knowledge of this client — everything you
need is in the room.

The room: <room path>

- Read only within that folder. Treat `_migration/` as off-limits — it is the
  build record, not the filing system.
- Start by reading the room's root README.md — it is the entry contract and
  tells you how the room works.
- Every filed document has a companion .md beside it holding its full text
  with page markers. Read companions, never binaries.
- Cite a file path and page for every fact you assert. If something the
  question implies should exist is absent, say so plainly and say how you
  know. Where a document defines a term, quote the definition before
  interpreting it. Where the registry summary and a document's own text
  disagree, the document governs.

Question: <question>
```

---

## Why each line is there

- **"No prior knowledge"** keeps the agent from padding answers with industry
  boilerplate — everything must trace to a document in the room.
- **`_migration/` off-limits** keeps answers on the filing system's own
  affordances (README → registry → companions), not the build ledger.
- **The entry-contract line** is the room's design working as intended: an
  agent that reads the root README knows where the registry, map, and rulebook
  are without being told.
- **Companions, never binaries** is what makes a scanned PDF answerable at all,
  and what makes every citation carry a page number.
- **The absence clause** is half the value. A room where every document has a
  registry row and every folder a stated scope makes *absence provable* — "that
  document is not here, and here is how I know" — instead of indistinguishable
  from a failed search.
- **Quote-then-interpret** forces the formal-definition → plain-English arc:
  the reader sees the contract language and the translation side by side.
- **The document governs** because registry summaries are generated metadata —
  they find documents; they do not decide questions.

## Asking good questions

- **The strongest shape is: define → plain English → apply.** "Quote what the
  contract formally covers, restate it plainly, and tell me whether X is
  covered" produces answers a layman, an auditor, and a lawyer can each use.
- **Half-remembered premises are fine — state them.** "My recollection is we
  negotiated an exception for X" lets the agent correct the memory from the
  document instead of playing along with it.
- **Targeted questions are cheap; sweeps are not.** "Which document governs
  today?" reads a handful of files. "Compile everything about Y" walks the
  registry and can read dozens. Both work; budget accordingly.
