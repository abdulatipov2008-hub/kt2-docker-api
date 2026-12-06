#!/bin/bash
LOG="$HOME/devops-kt1/app/logs/app.log"
COUNT=$(grep -c "ERROR" "$LOG")
if [ $COUNT -gt 0 ]; then
  echo "Найдено ошибок: $COUNT"
else
  echo "Ошибок не найдено"
fi
