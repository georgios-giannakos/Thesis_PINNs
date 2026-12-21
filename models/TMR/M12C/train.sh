#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/src"
python -u archive_training.py --interval 10000 -- airfoil_ke_corrected.py "$@"
