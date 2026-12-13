#!/bin/bash
cd "$(dirname "$0")" || exit 1
export PYTHONUTF8=1
python3 "make_study_packet.py"
result=$?
read -r -p "Press Return to close." unused
exit "$result"
