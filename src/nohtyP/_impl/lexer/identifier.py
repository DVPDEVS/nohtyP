from __future__ import annotations
from nohtyP._impl.globals.decorators import *
from nohtyP._impl.globals.types import *
from nohtyP._impl.lexer.tt import TT
import re
# Identify objects

@regex
@api_level(0)
class Identify:
	"""Identify lexical objects"""
	def identify_single(node :AST) -> AST:
		"""\
		Try to lexically identify a single AST node.  \n
		Modify the node if identifiable.
		"""
		try:
			#! nohtyP specific
			for cls, regex_string in TT.ELEM[langs.NOHTYP].items():
				if re.match(regex_string, node.raw_value): #* matched a known lexical form
					node.language = langs.NOHTYP
					node.classification = cls
					node.type = entry_types.Lexical
					return node
			#! Python specific
			for cls, regex_string in TT.ELEM[langs.PYTHON].items():
				if re.match(regex_string, node.raw_value): #* matched a known lexical form
					node.language = langs.PYTHON
					node.classification = cls
					node.type = entry_types.Lexical
					return node
			#! Generic
			for cls, regex_string in TT.ELEM[langs.GENERIC].items():
				if re.match(regex_string, node.raw_value):
					if cls == classes.Lexer_Known.Generic.TOKENIZER_FAIL:
						#* check if it matches the internal value
						for cls, regex_string in TT.ELEM[langs.NOHTYP].items():
							if re.match(regex_string, node.raw_value):
								node.language = langs.NOHTYP
								node.classification = cls
								node.type = entry_types.Lexical
								return node
						for cls, regex_string in TT.ELEM[langs.PYTHON].items():
							if re.match(regex_string, node.raw_value):
								node.language = langs.PYTHON
								node.classification = cls
								node.type = entry_types.Lexical
								return node
						#* no matches
						node.language = langs.UNSET
						node.classification = classes.UNSET
						node.type = entry_types.Lexical
						return node
					if cls == classes.Lexer_Known.Generic.UNKNOWN:
						node.add_issue(NohtyPError.NohtyPLexerSyntaxError("Unknown object"))
						node.language = langs.UNSET
						node.classification = classes.UNSET
						node.type = entry_types.Lexical
						return node
					#* matched a known lexical form
					node.language = langs.UNSET
					node.classification = cls
					node.type = entry_types.Lexical
					return node
		except Exception as e:
			raise NohtyPError.NohtyPLexerInternalFailure(f"Internal Lexer failure occurred:\n{e}") from e
		# shouldnt be possible to reach this point.
		raise NohtyPError.NohtyPLexerInternalFailure(f"Failed to identify element :\n{repr(node)}")
	def identify_series(elements :TokenSeries) -> ASTSeries:
		try:
			result = ASTSeries()
			for i in elements:
				result.append(Identify.identify_single(i))
			return result
		except Exception as e:
			raise NohtyPLexerInternalFailure from e
