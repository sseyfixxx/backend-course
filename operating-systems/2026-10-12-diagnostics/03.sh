#!/usr/bin/env bash
set -e
# Команда в условии if проверяется на успех, поэтому errexit её не прерывает.
if false; then echo 'Недостижимо'; fi
false
echo 'После false'
