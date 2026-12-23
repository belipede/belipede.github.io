@echo off
REM Double-click, or schedule in Task Scheduler (e.g. daily 6:00 AM).
REM Edit the path below to where you cloned belipede/ascend-data.
cd /d "%~dp0.."
python tools\ascend_sync.py --ascend-dir "%USERPROFILE%\Documents\GitHub\ascend-data"
