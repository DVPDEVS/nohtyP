from typing import Literal

# moved to a separate file to resolve cirvular imports

class SPDX_License_Identifers: # https://spdx.org/licenses/
	"""Enum of license identifiers. Shorthand name, SPDX ID value"""
	AGPL3_O: Literal[''] = "AGPL-3.0-only"
	AGPL3_L: Literal[''] = "AGPL-3.0-or-later"
	LGPL3_O: Literal[''] = "LGPL-3.0-only"
	LGPL3_L: Literal[''] = "LGPL-3.0-or-later"
	CCA4I:   Literal[''] = "CC-BY-4.0"
	MPL2:    Literal[''] = "MPL-2.0"
#* Comment style
#* Single-line comment in any style, eg. `# ` followed by the text `SPDX-License-Identifier`, a colon and whitespace,`: ` then the unquoted ID.
#? Should avoid false positive parsing.
