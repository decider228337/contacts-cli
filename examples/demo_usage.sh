#!/usr/bin/env bash

set -e

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

export PYTHONPATH="$ROOT_DIR/src"

echo "=== Справка ==="
python3 main.py --help

echo "=== Process ==="
python3 main.py \
    -i data/contacts.json \
    -o data/output.json \
    --mode process \
    --category работа \
    --domain example.com

echo "=== Analyze ==="
python3 main.py \
    -i data/contacts.json \
    -o data/output.json \
    --mode analyze \
    --search Иван

echo "=== Stats ==="
python3 main.py \
    -i data/contacts.json \
    -o data/output.json \
    --mode stats

echo "=== Завершено ==="