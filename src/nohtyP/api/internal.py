# SPDX-License-Identifier: AGPL-3.0-only
from nohtyP._impl.globals.decorators import api_level, license, SPDX_License_Identifers

__all__ = [
    "internal",
]

@license(SPDX_License_Identifers.AGPL3_O)
@api_level(0)
class internal:
    """Internal APIs"""
    #? this class is imported in __init__.py at root level
    class lexer:
        class objects:
            # class TT:
            #     from nohtyP.lexer.identifier import TT, TT_CTX, TT_NOHTYP, TT_PYTHON, REGEX_TT
            class types:
                from nohtyP._impl.globals.types import SPDX_License_Identifers, NohtyPBaseSyntaxError, NohtyPInternalFailure, NohtyPTokenizerInternalFailure, NohtyPLexerInternalFailure, NohtyPParserInternalFailure, NohtyPTranspilerInternalFailure, NohtyPTokenizerSyntaxError, NohtyPLexerSyntaxError, NohtyPParserSyntaxError, AnyNohtyPSyntaxError, entry_types, langs, classes, AST
            from nohtyP._impl.lexer.utils import lex_helpers
