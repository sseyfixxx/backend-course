#!/usr/bin/env bash
PS4='+ ${BASH_SOURCE##*/}:$LINENO:${FUNCNAME[0]:-main}: '
multiply() { echo "$(($1*$2))"; }
set -x
multiply 6 7
