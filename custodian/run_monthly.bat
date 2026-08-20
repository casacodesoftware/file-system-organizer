@echo off
rem Monthly deep-review pass - package template, installed into the room at
rem the handover (execution_rules, Part VIII): copied to
rem _custodian\run_monthly.bat with <room path> filled. Schedule it on the
rem 1st, or run it on demand when the morning report notes the review is due.
rem The pass writes the review packet and changes nothing - the rulings are
rem always a session with the owner.
rem
rem Same execution posture as run_daily.bat: owner's own profile by default;
rem under a service account, set ANTHROPIC_API_KEY in the account's
rem environment and append --dangerously-skip-permissions to the claude line.

cd /d "<room path>"
if not exist "_custodian\logs" mkdir "_custodian\logs"
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd"') do set RUNDATE=%%i
echo ===== monthly review started %RUNDATE% %TIME% ===== >> "_custodian\logs\monthly-%RUNDATE%.log"
type "_custodian\monthly_prompt.md" | claude -p >> "_custodian\logs\monthly-%RUNDATE%.log" 2>&1
echo ===== monthly review finished %TIME% ===== >> "_custodian\logs\monthly-%RUNDATE%.log"
