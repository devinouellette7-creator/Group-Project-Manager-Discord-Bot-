#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
SRC="$DIR/tasks.json"
DEST="{$BACKUP_DIR:-/config/backups}"

if [ ! -f "$SRC" ]; then
  echo "tasks.json not found at $SRC"
  exit 1
fi

mkdir -p "$DEST"
if cp "$SRC" "$DEST/tasks-$(date +%F).json"; then
  find "$DEST" -name "tasks-*.json" -mtime +14 -delete
  echo "Backup saved to $DEST"
else
  echo "Backup FAILED"
  exit 1
fi
