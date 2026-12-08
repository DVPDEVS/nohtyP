from __future__ import annotations
from nohtyP._impl.globals.decorators import regex, api_level
from nohtyP._impl.globals.types import *

@regex
@api_level(0)
class TT: # class so deco works
	"""\
	`.ELEM` holds regex definitions for lexically identifying elements.
	"""
	ELEM: dict[langs, dict[classes.Lexer_Known, str]] = {
		langs.NOHTYP: { #! nohtyP elements
		classes.Lexer_Known.nohtyP_specific.SEMICOLON           : r";", # shouldnt require boundaries but they wont hurt either #? ;
		classes.Lexer_Known.nohtyP_specific.BAREWORD            : r"^(?![0-9])\w+$",                #? <anything>                                #* sauce: https://regex101.com/r/L0MnX3/3 
		classes.Lexer_Known.nohtyP_specific.TYPE_DECLARATION    : r"^\*?(?![0-9])\w+\:$",           #? optional * followed by a bareword and a : #* sauce: https://regex101.com/r/lhwcEL/2 
		classes.Lexer_Known.nohtyP_specific.CBRACKET_LEFT       : r"\{",                            #? {
		classes.Lexer_Known.nohtyP_specific.CBRACKET_RIGHT      : r"\}",                            #? }
		classes.Lexer_Known.nohtyP_specific.BRACKET_LEFT        : r"\[",                            #? [
		classes.Lexer_Known.nohtyP_specific.BRACKET_RIGHT       : r"\]",                            #? ]
		classes.Lexer_Known.nohtyP_specific.CALL                : r"\(\)",                          #? ()
		classes.Lexer_Known.nohtyP_specific.PAREN_LEFT          : r"\(",                            #? (
		classes.Lexer_Known.nohtyP_specific.PAREN_RIGHT         : r"\)",                            #? )
		classes.Lexer_Known.nohtyP_specific.ASS_EQ              : r"=",                             #? =
		classes.Lexer_Known.nohtyP_specific.FLOW_Q              : r"\?",                            #? ?
		classes.Lexer_Known.nohtyP_specific.FLOW_HASH_Q         : r"#\?",                           #? #?
		classes.Lexer_Known.nohtyP_specific.FLOW_WHILE          : r"\?=",                           #? ?=
		classes.Lexer_Known.nohtyP_specific.SYMBOL_AT           : r"@",                             #? @
		classes.Lexer_Known.nohtyP_specific.TILDE               : r"~",                             #? ~
		classes.Lexer_Known.nohtyP_specific.CONDITION_AST_TILDE : r"\*~",                           #? *~
		classes.Lexer_Known.nohtyP_specific.ARROW_LEFT          : r"<-",                            #? <-
		classes.Lexer_Known.nohtyP_specific.ARROW_RIGHT         : r"->",                            #? ->
		classes.Lexer_Known.nohtyP_specific.EXCEPT_STORE        : r"\b(?<!\.)\*\$[\w\.]*(?!\.+)\b", #? *$<insert var>
		classes.Lexer_Known.nohtyP_specific.EXCEPT_GET          : r"\b(?<!\.)\$[\w\.]*(?!\.+)\b",   #? $<insert var>
		classes.Lexer_Known.nohtyP_specific.EXCEPT_HANDLE       : r"\*\?",                          #? *?
		classes.Lexer_Known.nohtyP_specific.EXCEPT_SET          : r"(?<!\.)\*set\ [-+]e(?!\.)",     #? *set -e/+e # case sensitive               #* sauce: https://regex101.com/r/3QG7Y0/1 
		classes.Lexer_Known.nohtyP_specific.KW_FETCH            : r"(?<!\.)fetch(?!\.)",            #? fetch      # case sensitive
		classes.Lexer_Known.nohtyP_specific.KW_MATCH            : r"(?<!\.)match(?!\.)",            #? match      # case sensitive
		}, langs.PYTHON: { #! Python elements
		# --- literals ---
		classes.Lexer_Known.Python_native.INT   : r"[+-]?(?:0b[01_]+|0o[0-7_]+|0x[\da-fA-F_]+|\d[\d_]*)(?![\w.])",             # Native int   -> 123, 0, -42, 0b1010, 0o77, 0xFF
		classes.Lexer_Known.Python_native.FLOAT : r"[+-]?(?:\d[\d_]*\.\d[\d_]*|\.\d[\d_]*|\d[\d_]*\.)(?:[eE][+-]?\d+)?",       # Native float -> 1.23, .5, 10., 1e10, -3.4e-2
		classes.Lexer_Known.Python_native.BOOL  : r"\b(?:True|False)\b",                                                       # Native bool  -> True, False
		classes.Lexer_Known.Python_native.NONE  : r"\bNone\b",                                                                 # NoneType     -> None
		classes.Lexer_Known.Python_native.STR   : '^(rf|fr|r|f|u|b|br|rb)?(\\"\\"\\"|\'\'\'|\\"|\'|´|`)((?!\\2)(.*)\\2|\\2)$', #* sauce : https://regex101.com/r/Hhihv5/5 
		# --- identifiers / keywords ---
		classes.Lexer_Known.Python_native.KEYWORD : r"\b(?:def|class|pass|break|continue|raise|with|yield|lambda|async|await|global|nonlocal|assert|del)\b", # Python keywords -> if, else, while, def, class, return, import
		# --- operators ---
		classes.Lexer_Known.Python_native.OP        : r"(?:\*\*|//|==|!=|<=|>=|<|>|\+|-|\*|/|%|=)",         # Operators            -> +, -, *, /, //, %, **, =, ==, !=, <, >, <=, >=, and, or, not, is, in
		classes.Lexer_Known.Python_native.AUGASSIGN : r"(?:\+=|-=|\*=|/=|//=|%=|\*\*=|&=|\|=|\^=|<<=|>>=)", # Augmented assignment -> +=, -=, *=, /=, //=, %=, **=, &=, |=, ^=, <<=, >>=
		classes.Lexer_Known.Python_native.BITOP     : r"(?:&|\||\^|~|<<|>>)",                               # Bitwise operators    -> &, |, ^, ~, <<, >> #! ~ will be consumed by earlier nohtyp lex
		classes.Lexer_Known.Python_native.COMPARE   : r"(?:==|!=|<=|>=|<|>|is(?:\s+not)?|in|not\s+in)",     # Comparison operators -> ==, !=, <, >, <=, >=, is, is not, in, not in
		classes.Lexer_Known.Python_native.LOGIC     : r"\b(?:and|or|not)\b",                                # Logical operators    -> and, or, not
		# --- punctuation ---
		classes.Lexer_Known.Python_native.COMMA    : r",",      # General punctuation -> :, ;, ., @, = (contextual), -> #! ->, ;, :, ., = and @ will be consumed by other lex
		classes.Lexer_Known.Python_native.DOT      : r"\.",     # Attribute access    -> . 
		classes.Lexer_Known.Python_native.COLON    : r":",      # Colon               -> : 
		classes.Lexer_Known.Python_native.ELLIPSIS : r"\.\.\.", # Ellipsis object     -> ... 
		# --- misc ---
		classes.Lexer_Known.Python_native.COMMENT : r"#.*", # Comment -> # comment text #! only really relevant in parser/lexical validation
		}, langs.GENERIC: { #! Generic elements
		classes.Lexer_Known.Generic.TOKENIZER_FAIL : r"¤( ´.+´ )¤", #? ¤( ´´ )¤
		classes.Lexer_Known.Generic.STAR           : r"\*",                          #? *
		classes.Lexer_Known.Generic.UNKNOWN        : r".*", 
		}
	}
