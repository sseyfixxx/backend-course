#!/usr/bin/env bash
find . -maxdepth 1 -type f -printf '%s\t%f\0' | sort -zn | tr '\0' '\n'
