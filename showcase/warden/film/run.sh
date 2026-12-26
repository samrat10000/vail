#!/bin/bash
# run.sh OUT [still] SHOTS...   quiet wrapper
cd "$(dirname "$0")"; source ../../../skills/vail/tools/env.sh; "$BLENDER" -b --factory-startup -P rough.py -- "$@" 2>&1 | grep -E --line-buffered "SHOT|BUILT|ALLDONE|Error|error|line [0-9]+|^  [a-z]+ [0-9.]+$|Traceback" | grep -v --line-buffered "INFO"
