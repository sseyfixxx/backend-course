#!/usr/bin/env bash
max_of_three() { local m=$1; (( $2>m )) && m=$2; (( $3>m )) && m=$3; echo "$m"; }
max_of_three "$@"
