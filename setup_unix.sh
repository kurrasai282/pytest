#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for app in app1_users app2_calculator app3_products app4_monitoring app5_gateway; do
  echo "Setting up $app"
  python3 -m venv "$app/.venv"
  "$app/.venv/bin/python" -m pip install -r "$app/requirements.txt" -e ./shared_package
done
echo "Ready. See README.md to run the APIs."
