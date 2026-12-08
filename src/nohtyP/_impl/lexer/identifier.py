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
	def identify_single(element :tuple[str,int]) -> AST:
		"""Try to identify a single lexical object in a `str` container"""
		try:
			elem_string :str = element[0]
			for object, regex_string in TT.ELEM.items():
				if re.match(regex_string, elem_string):
					if object == TT.ELEM[classes.Lexer_Known.Generic.TOKENIZER_FAIL][1]: #? Comparing the `LexType` object
						ret = AST(element, object)
						#* should check if it matches anyways
						# ret & NohtyPTokenizerSyntaxError("Unknown object", element)
						return ret
					if object == TT.ELEM[classes.Lexer_Known.Generic.UNKNOWN][1]: #? Comparing the `LexType` object
						ret = AST(element, object)
						ret.add_issue(NohtyPError.NohtyPLexerSyntaxError("Unknown object"))
						return ret
					return AST(element, object)
			# shouldnt be possible to reach this branch. might raise an internal error here bc it just should not happen
			ret = AST(ele)
			NohtyPError.NohtyPLexerInternalFailure(f"Failed to identify element.")
		except Exception as e:
			raise NohtyPLexerInternalFailure from e
	def identify_series(elements :TokenSeries) -> ASTSeries:
		try:
			result = ASTSeries()
			for i in elements:
				result.append(Identify.identify_single(i))
			return result
		except Exception as e:
			raise NohtyPLexerInternalFailure from e
