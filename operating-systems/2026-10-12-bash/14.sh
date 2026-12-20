#!/usr/bin/env bash
count_files() { find "$1" -maxdepth 1 -type f -printf . | wc -c; }
count_files "${1:-.}"
