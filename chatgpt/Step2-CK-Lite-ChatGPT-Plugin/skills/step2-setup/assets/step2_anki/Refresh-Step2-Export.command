#!/bin/bash
cd "$(dirname "$0")" || exit 1
export PYTHONUTF8=1
python3 "export_anki_step2.py"
result=$?
read -r -p "Press Return to close." unused
exit "$result"
