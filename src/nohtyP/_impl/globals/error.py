from typing import Union

#! NohtyP errors
class NohtyPBaseSyntaxError(RuntimeError):
	"""
	Base SyntaxError class for NohtyP-related errors.
	"""
	def __init__(self, message: str = "No context given") -> None:
		super().__init__(message)

class NohtyPInternalFailure(SystemError):
	"""
	Base SystemError class for NohtyP internal failures.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args) -> None:
		super().__init__(*args)

class NohtyPTokenizerInternalFailure(NohtyPInternalFailure):
	"""
	Internal Tokenizer failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args) -> None:
		super().__init__(*args)

class NohtyPLexerInternalFailure(NohtyPInternalFailure):
	"""
	Internal Lexer failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args) -> None:
		super().__init__(*args)

class NohtyPParserInternalFailure(NohtyPInternalFailure):
	"""
	Internal Parser failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args) -> None:
		super().__init__(*args)

class NohtyPTranspilerInternalFailure(NohtyPInternalFailure):
	"""
	Internal Transpiler failure.  \n
	Please report any occurrence to the developer along with the traceback.
	"""
	def __init__(self, *args) -> None:
		super().__init__(*args)

class NohtyPTokenizerSyntaxError(NohtyPBaseSyntaxError):
	"""
	Tokenizer error:  \n
	Failure to tokenize the input.  \n
	By definition, represents the input not being a recognizable token.
	"""
	def __init__(self, message: str = "No context given") -> None:
		super().__init__(message)

class NohtyPLexerSyntaxError(NohtyPBaseSyntaxError):
	"""
	Lexer error:  \n
	Failure to lexically validate or parse the input.
	"""
	def __init__(self, message: str = "No context given") -> None:
		super().__init__(message)

class NohtyPParserSyntaxError(NohtyPBaseSyntaxError):
	"""
	Parser error:  \n
	Failure to syntactically validate or semantically parse the input.
	"""
	def __init__(self, message: str = "No context given") -> None:
		super().__init__(message)

#* syntax error union
AnyNohtyPSyntaxError = Union[NohtyPBaseSyntaxError, NohtyPTokenizerSyntaxError, NohtyPLexerSyntaxError, NohtyPParserSyntaxError]
