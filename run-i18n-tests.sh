#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2024-2026 Graz University of Technology.
# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

# Usage:
#   ./run-i18n-tests.sh
#
# Extracts the messages with the [tool.babel] mapping of pyproject.toml and
# checks that every catalog has an entry, not fuzzy, for each of them.

# Quit on errors
set -o errexit

# Quit on unbound symbols
set -o nounset

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

pybabel extract -F pyproject.toml --add-comments=NOTE \
  -o "$tmp/messages.pot" invenio_override

python - "$tmp/messages.pot" invenio_override/translations <<'PYTHON'
import pathlib
import sys

from babel.messages.pofile import read_po

pot_path, translations = sys.argv[1], pathlib.Path(sys.argv[2])
with open(pot_path, "rb") as pot_file:
    wanted = {message.id for message in read_po(pot_file) if message.id}

failed = False
for po_path in sorted(translations.glob("*/LC_MESSAGES/messages.po")):
    with open(po_path, "rb") as po_file:
        catalog = read_po(po_file)
    missing = sorted(str(msgid) for msgid in wanted if catalog.get(msgid) is None)
    fuzzy = sorted(
        str(message.id) for message in catalog if message.id and message.fuzzy
    )
    for label, ids in (("missing", missing), ("fuzzy", fuzzy)):
        for msgid in ids:
            print(f"{po_path}: {label}: {msgid!r}")
            failed = True

sys.exit(1 if failed else 0)
PYTHON
