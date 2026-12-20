#!/usr/bin/env bash
safe_div() {
    if (( $2 == 0 )); then echo 'Нулевой делитель' >&2; return 1; fi
    echo "$(($1/$2))"
}
safe_div 10 2; echo "Статус: $?"
safe_div 10 0; echo "Статус: $?"
