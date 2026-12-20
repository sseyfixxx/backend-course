#!/usr/bin/env bash
test -f /etc/passwd && echo 'Файл есть' || echo 'Файла нет'
echo "Статус последней команды вывода: $?"
