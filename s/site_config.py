# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

import re

DECK_GLOB = '[0-9][0-9][0-9][0-9]-*'
DECK_NAME = re.compile(r'[0-9]{4}-[a-z0-9]+(?:-[a-z0-9]+)*')
