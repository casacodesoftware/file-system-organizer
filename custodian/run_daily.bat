@echo off
rem Daily custodian sweep - package template, installed into the room at the
rem handover (execution_rules, Part VIII): copied to _custodian\run_daily.bat
rem with <room path> filled. Re-running the handover refreshes the copy.
rem
rem It changes directory to the room, pipes the daily brief into a headless
rem agent, and appends the transcript to _custodian\logs\.
rem
rem This launcher assumes the OWNER'S OWN PROFILE: model access rides the
rem existing Claude Code login, and permissions come from the agent's saved
rem allowlist. Under a dedicated service account instead (the account, not
rem the prompt, is the sandbox): set ANTHROPIC_API_KEY in that account's
rem environment and append --dangerously-skip-permissions to the claude line.

cd /d "<room path>"
if not exist "_custodian\logs" mkdir "_custodian\logs"
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd"') do set RUNDATE=%%i
echo ===== daily sweep started %RUNDATE% %TIME% ===== >> "_custodian\logs\daily-%RUNDATE%.log"
type "_custodian\daily_prompt.md" | claude -p >> "_custodian\logs\daily-%RUNDATE%.log" 2>&1
echo ===== daily sweep finished %TIME% ===== >> "_custodian\logs\daily-%RUNDATE%.log"
