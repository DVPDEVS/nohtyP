from __future__ import annotations
from nohtyP._impl.globals.decorators import *
from typing import Union, Literal, Any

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
	"entry_types",
	"langs",
	"classes",
	"AST",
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
	Failure to tokenize the input.  \n
	By definition, represents the input not being a recognizable token.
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
@api_level(1)
class entry_types:
	Token   = "Token"   # raw tokens, loosely conforming
	Lexical = "Lexical" # verified supported items (tt.py), strongly conformant
	ASTForm = "ASTForm" # abstracted form (Abstract Syntax Tree)

#* General issue list with int+str|AnyNohtyPSyntaxError
#? Tokens are a very loose format, pure int+string entry (pos-val)
#? Lexical items match a regex form defined in lexer/tt.py, two metadata strings
#? Abstracted form has a definable classification as per parser/types.py, overwrites one prev str

@api_level(1)
class langs:
	NOHTYP = "NOHTYP"
	PYTHON = "PYTHON"
	GENERIC = "GENERIC"
	# Default values
	UNSET = 'UNSET'

@api_level(1)
class classes:
	# Default values
	UNSET = 'UNSET' # also used for tokens bc they dont have a class
	class Lexer_Known: # complete elements
		class nohtyP_specific:
			SEMICOLON           = "SEMICOLON"           #? ;
			BAREWORD            = "BAREWORD"            #? <anything>
			TYPE_DECLARATION    = "TYPE_DECLARATION"    #? optional * followed by a bareword and a :
			CBRACKET_LEFT       = "CBRACKET_LEFT"       #? {
			CBRACKET_RIGHT      = "CBRACKET_RIGHT"      #? }
			BRACKET_LEFT        = "BRACKET_LEFT"        #? [
			BRACKET_RIGHT       = "BRACKET_RIGHT"       #? ]
			CALL                = "CALL"                #? ()
			PAREN_LEFT          = "PAREN_LEFT"          #? (
			PAREN_RIGHT         = "PAREN_RIGHT"         #? )
			ASS_EQ              = "ASS_EQ"              #? =
			FLOW_Q              = "FLOW_Q"              #? ?
			FLOW_HASH_Q         = "FLOW_HASH_Q"         #? #?
			FLOW_WHILE          = "FLOW_WHILE"          #? ?=
			SYMBOL_AT           = "SYMBOL_AT"           #? @
			TILDE               = "TILDE"               #? ~
			CONDITION_AST_TILDE = "CONDITION_AST_TILDE" #? *~
			ARROW_LEFT          = "ARROW_LEFT"          #? <-
			ARROW_RIGHT         = "ARROW_RIGHT"         #? ->
			EXCEPT_STORE        = "EXCEPT_STORE"        #? *$<insert var>
			EXCEPT_GET          = "EXCEPT_GET"          #? $<insert var>
			EXCEPT_HANDLE       = "EXCEPT_HANDLE"       #? *?
			EXCEPT_SET          = "EXCEPT_SET"          #? *set -e/+e
			KW_FETCH            = "KW_FETCH"            #? fetch
			KW_MATCH            = "KW_MATCH"            #? match
		class Python_native:
			INT       = "INT"
			FLOAT     = "FLOAT"
			BOOL      = "BOOL"
			NONE      = "NONE"
			STR       = "STR"
			KEYWORD   = "KEYWORD"
			OP        = "OP"
			AUGASSIGN = "AUGASSIGN"
			BITOP     = "BITOP"
			COMPARE   = "COMPARE"
			LOGIC     = "LOGIC"
			COMMA     = "COMMA"
			DOT       = "DOT"
			COLON     = "COLON"
			ELLIPSIS  = "ELLIPSIS"
			LAMBDA    = "LAMBDA"
			YIELD     = "YIELD"
			AWAIT     = "AWAIT"
			ASYNC     = "ASYNC"
			COMMENT   = "COMMENT"
		class Generic:
			TOKENIZER_FAIL = "TOKENIZER_FAIL" #? ¤__NOHTYP_NOT_TOKENIZABLE__¤()
			STAR           = "STAR"           #? *
			UNKNOWN        = "UNKNOWN"
	class AST_Known: # abstract - structures/generic types most of all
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
	"""\
	NohtyP class for lang objects during parsing/transpilation  \n
	Nominally this class is intended to have a main node of `0, '', <any>, *` serving as tree root.  
	That way it can act as a proper AST from document root :3  \n
	Child entries SHOULD have the same type as parent.\
	"""
	__slots__ = ['subentries', 'position', 'raw_value', 'issues', 'language', 'classification', 'type']
	def __init__(node,
			position: int,
			raw_value: str,
			entry_type: entry_types,
			*,
			language: langs = langs.UNSET,
			classification: classes = classes.UNSET
			) -> None:
		node.subentries: list[AST] = []
		"""Children of the current node"""
		node.position: int = position
		"""Position in text as parsed by Tokenizer"""
		node.raw_value: str = raw_value
		"""Raw text value as parsed by Tokenizer"""
		node.issues: list[str|AnyNohtyPSyntaxError] = []
		"""Any known problems having occurred during any stage of parsing"""
		node.language: langs = language
		"""Lexer parsed definition origin of the node's raw value (nohtyP, Python, both/neither (Generic))"""
		node.classification: classes = classification
		"""Classification of the the current node (value types, structures, keywords, etc. )"""
		node.type: entry_types = entry_type
		"""Type of node.  \n
		```plaintext
		Token   == Loosely conforming token strings, raw value
		Lexical == Lexically identified items
		ASTForm == Abstract grouping
		```
		"""
	# out
	def __str__(node) -> str: # only the current item, basic info
		return f"'{node.raw_value}'({node.classification})@{node.position}"
	def __repr__(node) -> str: # subitems too
		lines = [
			f"nohtyP AST form entry",
			f"Meta: {node.classification}::{node.type} @{node.position}",
			f"'{node.raw_value}' ({node.language})",
			f"Issues: {len(node.issues)}",
			f"Subentries: {len(node.subentries)}" ]
		for entry in node.subentries:
			lines.extend("\t" + line for line in repr(entry).splitlines())
		return "\n".join(lines)
	def __iter__(node): yield from node.subentries # 'Series' type actions
	def __len__(node) -> int: return len(node.subentries) # 'Series' type actions
	def __getitem__(node, index: int) -> AST: return node.subentries[index] # 'Series' type actions
	def collect_issues(node) -> dict[int,tuple[str|AnyNohtyPSyntaxError, ...]]:
		"""\
		Collect a read-only recursive dict of issues by tree index  \n
		`-1` is current node, 0 onwards are children.  \n
		```python
		{
		    -1: ("root issue"),
		    0: {
		        -1: ("left issue")
		    },
		    1: {
		        -1: (),
		        0: {
		            -1: ("nested issue")
		        }
		    }
		}
		```"""
		issues = {-1:tuple(node.issues)} # immutable container of shared issue references (shallow copy by-ref)
		for entry_i, entry in enumerate(node.subentries):
			issues[entry_i] = entry.collect_issues()
		return issues
	def collect_issue_count(node) -> int:
		"""Sum up count of issues recursively"""
		return len(node.issues) + sum(
			(entry.collect_issue_count() for entry in node.subentries)
			)
	def collect_issues_by_position(node) -> dict[int, tuple[str|AnyNohtyPSyntaxError, ...]]:
		"""\
		Recursively collect issues in a 1D dict, associated with position  \n
		```python
		{
		    0: ('issue'),
		    1: (
		        'issue-two',
		        'issue::3',
		        ),
		}
		```"""
		collected: dict[int, list] = {}
		def walk(entry) -> None:
			collected.setdefault(entry.position, []).extend(entry.issues)
			for entry in entry.subentries:
				walk(entry)
		walk(node)
		return {pos: tuple(items) for pos, items in collected.items()}
	def collect_entries(node,
		position_field: bool = True,
		value_field: bool = True,
		meta_field: bool = True,
		) -> list[list[int|str|dict[str, Any]]]:
		"""\
        Recursively collect the tree as a flat, depth-first list of entries  \n
        Each entry is a list of the enabled fields, in this order:  \n
        position, raw value, meta dict (language, type, classification)  \n
        ```python
        [
            [0, '', {'language': ..., 'type': ..., 'classification': ...}],
            [4, 'x', {'language': ..., 'type': ..., 'classification': ...}],
        ]
        ```"""
		collected: list[list[int|str|dict[str, Any]]] = []
		def walk(entry: AST) -> None:
			entry: list[int|str|dict[str, Any]] = []
			if position_field:
				entry.append(entry.position)
			if value_field:
				entry.append(entry.raw_value)
			if meta_field:
				entry.append({'language': entry.language, 'type': entry.type, 'classification': entry.classification})
			collected.append(entry)
			for child in entry.subentries: walk(child)
		walk(node)
		return collected
	# in
	def __iadd__(node, entry: AST): node.subentries.append(entry); return node
	def add_subentry(node, entry: AST): node.subentries.append(entry)
	def __iand__(node, issue:str|AnyNohtyPSyntaxError): node.issues.append(issue); return node
	def add_issue(node, issue:str|AnyNohtyPSyntaxError): node.issues.append(issue)

#! optional additions pulled from other types


	# def format_list(self, include_position: bool = False) -> list[list[str, str, str]] | list[tuple[str, str, str, int]]:
	# 	return [
	# 		[ str(object._ltype._lang), object._ltype._name, object.value() ]
	# 		for object in self.objectlist
	# 	] if not include_position else [
	# 		( str(object._ltype._lang), object._ltype._name, object.value(), object.position() )
	# 		for object in self.objectlist
	# 	]
