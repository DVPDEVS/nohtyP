from nohtyP._impl.globals.decorators import *
from typing import Union, Literal

__all__ = [
	"SPDX_License_Identifers",
	"NohtyPBaseSyntaxError",
	"NohtyPInternalFailure",
	"NohtyPTokenizerInternalFailure",
	"NohtyPLexerInternalFailure",
	"NohtyPParserInternalFailure",
	"NohtyPTranspilerInternalFailure",
	"NohtyPTokenizerSyntaxError",
	"NohtyPLexerSyntaxError",
	"NohtyPParserSyntaxError",
	"AnyNohtyPSyntaxError",
]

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

#! NohtyP errors
class NohtyPBaseSyntaxError(RuntimeError):
	"""
	Base SyntaxError class for NohtyP-related errors.
	"""
	def __init__(self, message: str, cause: str|tuple[str,int] = "Unknown") -> None:
		super().__init__(message, cause)

class NohtyPInternalFailure(SystemError):
	"""
	Base SystemError class for NohtyP internal failures.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args):
		super().__init__(*args)

class NohtyPTokenizerInternalFailure(NohtyPInternalFailure):
	"""
	Internal Tokenizer failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args):
		super().__init__(*args)

class NohtyPLexerInternalFailure(NohtyPInternalFailure):
	"""
	Internal Lexer failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args):
		super().__init__(*args)

class NohtyPParserInternalFailure(NohtyPInternalFailure):
	"""
	Internal Parser failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args):
		super().__init__(*args)

class NohtyPTranspilerInternalFailure(NohtyPInternalFailure):
	"""
	Internal Transpiler failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args):
		super().__init__(*args)

class NohtyPTokenizerSyntaxError(NohtyPBaseSyntaxError):
	"""
	Tokenizer error:  \n
	Failure to tokenize the input.
	"""
	def __init__(self, message: str, cause: str|tuple[str,int] = "Unknown") -> None:
		super().__init__(message, cause)

class NohtyPLexerSyntaxError(NohtyPBaseSyntaxError):
	"""
	Lexer error:  \n
	Failure to lexically validate or parse the input.
	"""
	def __init__(self, message, cause: str|tuple[str,int] = "Unknown") -> None:
		super().__init__(message, cause)

class NohtyPParserSyntaxError(NohtyPBaseSyntaxError):
	"""
	Parser error:  \n
	Failure to syntactically validate or semantically parse the input.
	"""
	def __init__(self, message: str, cause: str|tuple[str,int] = "Unknown") -> None:
		super().__init__(message, cause)

#* syntax error union
AnyNohtyPSyntaxError = Union[NohtyPBaseSyntaxError, NohtyPTokenizerSyntaxError, NohtyPLexerSyntaxError, NohtyPParserSyntaxError]

#* AST support - entry classification
@api_level(0)
class entry_types:
	Token   = "Token"   # raw tokens, loosely conforming
	Lexical = "Lexical" # verified supported items (tt.py), strongly conformant
	ASTForm = "ASTForm" # abstracted form (Abstract Syntax Tree)

#* General issue list with int+str|AnyNohtyPSyntaxError
#? Tokens are a very loose format, pure int+string entry (pos-val)
#? Lexical items match a regex form defined in lexer/tt.py, two metadata strings
#? Abstracted form has a definable classification as per parser/types.py, overwrites one prev str

@api_level(0)
class langs:
	NOHTYP = "NOHTYP"
	PYTHON = "PYTHON"
	GENERIC = "GENERIC"
	# Default values
	UNSET = 'UNSET'

@api_level(0)
class classes:
	# Default values
	UNSET = 'UNSET'
	# Names
	IDENTIFIER = "IDENTIFIER"
	# Literals
	NUMBER  = "NUMBER"
	STRING  = "STRING"
	BOOLEAN = "BOOLEAN"
	NONE    = "NONE"
	LITERAL = "LITERAL"
	# Collections
	CONTAINER = "CONTAINER"
	# Expressions
	FUNCTION_CALL = "FUNCTION_CALL"
	ATTRIBUTE     = "ATTRIBUTE"
	INDEX         = "INDEX"
	SLICE         = "SLICE"
	UNARY_OP      = "UNARY_OP"
	BINARY_OP     = "BINARY_OP"
	COMPARISON    = "COMPARISON"
	LOGICAL_OP    = "LOGICAL_OP"
	TERNARY       = "TERNARY"
	# Comprehensions
	LIST_COMPREHENSION   = "LIST_COMPREHENSION"
	DICT_COMPREHENSION   = "DICT_COMPREHENSION"
	SET_COMPREHENSION    = "SET_COMPREHENSION"
	GENERATOR_EXPRESSION = "GENERATOR_EXPRESSION"
	# Assignment
	BINARY_OP           = "BINARY_OP"
	ASSIGNMENT          = "ASSIGNMENT"
	COMPOUND_ASSIGNMENT = "COMPOUND_ASSIGNMENT"
	# Keywords
	MATCH    = "MATCH"
	RETURN   = "RETURN"
	YIELD    = "YIELD"
	RAISE    = "RAISE"
	BREAK    = "BREAK"
	CONTINUE = "CONTINUE"
	PASS     = "PASS"
	# Definitions
	FUNCTION = "FUNCTION"
	LAMBDA   = "LAMBDA"
	CLASS    = "CLASS"
	# Imports
	IMPORT      = "IMPORT"
	FROM_IMPORT = "FROM_IMPORT"
	# Context Management
	WITH = "WITH" # undecided syntax
	# Async
	ASYNC_FUNCTION = "ASYNC_FUNCTION"
	AWAIT          = "AWAIT"
	ASYNC_FOR      = "ASYNC_FOR"   # undecided syntax
	ASYNC_WITH     = "ASYNC_WITH" # undecided syntax
	# Decorators
	DECORATOR = "DECORATOR"
	# Typing
	TYPE_DECLARATION = "TYPE_DECLARATION"
	...
	# add whatever structures here, like comprehensions, dicts, typedecls, classes

#* AST type
@api_level(1)
class AST:
	"""
	NohtyP class for lang objects during parsing/transpilation
	"""
	__slots__ = ['sub_entries', 'position', 'raw_value', 'known_issues', 'language', 'classification', 'type']
	def __init__(self,
			position:int,
			raw_value:str,
			entry_type: entry_types,
			*,
			language:langs = langs.UNSET,
			classification:classes = classes.UNSET
			):
		sub_entries:    list[AST] = []
		position:       int = position
		raw_value:      str = raw_value
		known_issues:   list[str|AnyNohtyPSyntaxError] = []
		language:       langs = language
		classification: classes = classification
		type:           entry_types = entry_type


