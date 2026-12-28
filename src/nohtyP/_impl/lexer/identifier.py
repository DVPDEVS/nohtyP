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
		def _identify_single_lang(lang: langs) -> bool:
			for cls, regex_string in TT.ELEM[lang].items():
				if re.fullmatch(regex_string, node.raw_value): #* matches a known lexical form
					node.language = lang
					node.classification = cls
					node.type = entry_types.Lexical
					return True
			return False
		try:
			#! nohtyP specific
			if _identify_single_lang(langs.NOHTYP): return node
			#! Python specific
			if _identify_single_lang(langs.PYTHON): return node
			#! Generic
			if _identify_single_lang(langs.GENERIC):
				if node.classification == classes.Lexer_Known.Generic.UNKNOWN: # friendly reminder that unknown should match '.*'
					node.add_issue(NohtyPError.NohtyPLexerSyntaxError("Unknown object")) #* Add an issue before returning
				return node
		except Exception as e:
			raise NohtyPError.NohtyPLexerInternalFailure(f"Internal Lexer failure occurred:\n{e}") from e
		# shouldnt be possible to reach this point.
		raise NohtyPError.NohtyPLexerInternalFailure(f"[!NoReach]\nFailed to identify element:\n{repr(node)}\nIssues:{node.collect_issues()}") # considering using tags for nominally impossible errors
	def identify_series(elements :AST) -> AST:
		try:
			result = AST(0, '', entry_types.Lexical)
			for i in elements:
				result.add_subentry(Identify.identify_single(i))
			return result
		except Exception as e:
			raise NohtyPError.NohtyPLexerInternalFailure(f"Unkown error occurred! Dumping AST tree:\n{result.collect_entries()}") from e
