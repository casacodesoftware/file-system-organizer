# The Custodian's Home — `_custodian/`

_Ships in the package as `custodian/`; lands in every room as `_custodian/`. Pass 7 installs this README with the folder; the handover ([execution_rules](../rulebook/execution_rules.md), Part VIII) installs the runnable pieces._

This folder is the custodian's own workspace — room metadata beside
`_migration/`, outside the taxonomy, excluded from every share or diligence
cut. Everything in it is agent-written: you read, you rule on proposals, and
you edit nothing here by hand.

**The custodian in one paragraph.** The organizer built the room once; the
custodian keeps it true — the same agent, daily, running from the room's
own law (`04_Rulebook/`). One process with full-tree access runs the sweep
centrally; everyone else's agent works inside the permissions they already
have, and nobody gains access through the system. Reconciliation, never
human discipline: humans review, agents work.

## What lives here

| | |
|---|---|
| `daily_prompt.md` | the daily brief the scheduled agent runs — installed at handover, room path filled |
| `run_daily.bat` | the daily launcher the schedule fires: pipes the brief into a headless agent, logging to `logs/` |
| `monthly_prompt.md` | the deep review's brief — the full pass that produces the review packet, never a structural change |
| `run_monthly.bat` | the monthly launcher — schedule it, or run on demand when the morning report nudges |
| `reports/` | the morning reports (one per run, dated) and the monthly review packets (`monthly-<YYYY-MM>.md`) |
| `proposals/` | pending change-protocol proposals — evidence + suggested edit, one file each; removed when ruled |
| `watchlist.md` | deferred decisions and the trigger that reopens each |
| `rename_ledger.csv` | one row per approved move/rename: date, old path, new path, the rule or approval behind it, citations re-pointed |
| `it_handoff.md` | generated at handover where an IT team registers the schedule |
| `logs/` | the launcher's appended transcripts |

## The morning report

One page, written for a five-minute read: **filed** (what arrived and where
it went) · **flags** (vanished files, placement doubts, watchlist trips) ·
**proposals awaiting a yes** (one line each, pointing at the proposal file) ·
**gate status**. The steady-state morning report is *reading, not
approving* — if it demands decisions every day, something upstream is wrong.

## The monthly deep review

Daily is facts; monthly is structure — and it runs in two halves. The
**mechanical pass** (`monthly_prompt.md` — scheduled, or on demand when the
morning report nudges) does the full work headlessly: a complete
registry↔disk reconciliation (not the delta), the gates re-run, the
proposal backlog verified and ranked, watchlist triggers, and the
category-worthiness re-checks — has a conditional folder earned its wall,
has a recurring stream earned its date shard, is a category starving? It
changes nothing structural; its output is the **review packet**
(`reports/monthly-<YYYY-MM>.md`). The **ruling session** is you: read the
packet with your agent, rule item by item, and approved changes execute as
migrations — rename ledger written, citations re-pointed, gates green.

## Truth, after the build

`reconcile_run.py` proves the **build**, once — count in equals count out
for the migration that made the room. It is not a steady-state monitor.
Afterwards, truth is the gate plus the sweep, and the rename ledger is the
chain of custody between them.

## Notes

- The sweep is idempotent — a missed night costs nothing but delay; run it
  by hand any morning.
- Anyone's personal agent may file through `00_Inbox/` within their own
  permissions; the custodian registers it on the next sweep.
- The morning report routes to whoever holds full access.
- A daily delta on a quiet room is a small, bounded run — either meter
  (subscription or API) handles it comfortably.
- To reinstall or refresh after a package update, a machine change, or a
  deferral: ask your agent to re-run the handover.
