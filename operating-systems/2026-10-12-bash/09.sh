#!/usr/bin/env bash
for ((i=1;i<=3;i++)); do
    read -rs -p 'Учебный пароль: ' answer || exit 1
    echo
    if [[ $answer == secret ]]; then echo 'Доступ разрешён'; exit 0; fi
done
echo 'Попытки исчерпаны'; exit 1
