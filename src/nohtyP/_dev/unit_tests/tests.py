import unittest
from sys import argv
# from nohtyP.lexer.identifier import TT
from nohtyP._impl.globals.decorators import *
from nohtyP._impl.globals.types import *
from nohtyP._impl.lexer.tokenizer import *
from nohtyP._impl.lexer.identifier import Identify

__all__ = [
	"Tokenizer",
	"Display_Types",
	"Lexer",
	"modes",
]

class modes:
	verbmode:bool = False
	quietmode: bool = False
	showmode: bool = False

#! addition of expected postions was done using perplexity (https://www.perplexity.ai) due to the significant amount of data
#! i will be looking through and checking as well as verifying using the tokenizer itself.
#! still, no generative ai has been used for the code in this repo

@test
class Tokenizer(unittest.TestCase):
	class base:
		strings = [
			"""sejejfoise () + *? f"ghjkl" r'''test2''' #? |= ]""",
			"# comment to newline chars\n\n(should appear separate)",
			'"""multiline bare string\nhere"""',
			"all_symbols + - == %= ! //= @ . , ; ({[]}) <- -> ~ $ehh *$o_ *type:",
			'"unterminated bare single quote string',
			'"""unterminated bare triple quote string',
			"fr'unterminated raw format string",
			"'''string to''''new string''''without space'''",
		]
		results = [[] for _ in strings]
		expected = [
			[[0, ''], # parent node
			[0, 'sejejfoise'], [11, '()'], [14, '+'], [16, '*?'], [19, 'f"ghjkl"'], [28, "r'''test2'''"], [41, '#?'], [44, '|='], [47, ']']],
			[[0, ''], [0, '# comment to newline chars'], [28, '('], [29, 'should'], [36, 'appear'], [43, 'separate'], [51, ')']],
			[[0, ''], [0, '"""multiline bare string\nhere"""']],
			[[0, ''], [0, 'all_symbols'], [12, '+'], [14, '-'], [16, '=='], [19, '%='], [22, '!'], [24, '//='], [28, '@'], [30, '.'], [32, ','], [34, ';'], [36, '('], [37, '{'], [38, '['], [39, ']'], [40, '}'], [41, ')'], [43, '<-'], [46, '->'], [49, '~'], [51, '$ehh'], [56, '*$o_'], [61, '*type:']],
			[[0, ''], [0, '"unterminated bare single quote string']],
			[[0, ''], [0, '"""unterminated bare triple quote string']],
			[[0, ''], [0, "fr'unterminated raw format string"]],
			[[0, ''], [0, "'''string to'''"], [15, "'new string'"], [27, "'''without space'''"]],
		]
	class valid_nums:
		ints = [
			# Integers (decimal)
			"+0", "+1", "+123", "0", "1", "123", "-0", "-1", "-123",
			# Integers with underscores
			"+1_000", "1_000", "-1_000", "123_456_789",
			# Binary
			"+0b0", "+0b1010", "0b0", "0b1010", "-0b0", "-0b1010", "0b1010_1100",
			# Octal
			"+0o0", "+0o755", "0o0", "0o755", "-0o0", "-0o755", "0o7_5_5",
			# Hex
			"+0x0", "+0xFF", "0x0", "0xFF", "-0x0", "-0xFF", "0xDEAD_BEEF",
		]
		floats = [
			# Floats with leading integer part
			"+0.0", "+1.0", "+123.456", "0.0", "1.0", "123.456", "-0.0", "-1.0", "-123.456",
			# Floats without leading integer part
			"+.0", "+.5", ".0", ".5", "-.0", "-.5",
			# Floats with trailing decimal point
			"+1.", "+123.", "1.", "123.", "-1.", "-123.",
			# Floats with underscores
			"1_000.000_001", ".123_456", "123_456.",
		]
		scientifics = [
			# Scientific notation (integer mantissa)
			"+1e0", "+1e1", "+1e-1", "+1E+1", "1e0", "1e1", "1e-1", "1E+1", "-1e0", "-1e1", "-1e-1", "-1E+1",
			# Scientific notation (float mantissa)
			"+1.5e2", "+.5e2", "+1.e2", "1.5e2", ".5e2", "1.e2", "-1.5e2", "-.5e2", "-1.e2",
			# Scientific notation with underscores
			"1_000e3", "1.234_567e8", "1_2_3.4_5_6E-7",
		]
		results_ints = [ [] for _ in ints ] 
		results_floats = [ [] for _ in floats ] 
		results_scis = [ [] for _ in scientifics ] 
		expected_ints = [
			[[0, ''], [0, '+'], [1, '0']],
			[[0, ''], [0, '+'], [1, '1']],
			[[0, ''], [0, '+'], [1, '123']],
			[[0, ''], [0, '0']],
			[[0, ''], [0, '1']],
			[[0, ''], [0, '123']],
			[[0, ''], [0, '-'], [1, '0']],
			[[0, ''], [0, '-'], [1, '1']],
			[[0, ''], [0, '-'], [1, '123']],
			[[0, ''], [0, '+'], [1, '1_000']],
			[[0, ''], [0, '1_000']],
			[[0, ''], [0, '-'], [1, '1_000']],
			[[0, ''], [0, '123_456_789']],
			[[0, ''], [0, '+'], [1, '0b0']],
			[[0, ''], [0, '+'], [1, '0b1010']],
			[[0, ''], [0, '0b0']],
			[[0, ''], [0, '0b1010']],
			[[0, ''], [0, '-'], [1, '0b0']],
			[[0, ''], [0, '-'], [1, '0b1010']],
			[[0, ''], [0, '0b1010_1100']],
			[[0, ''], [0, '+'], [1, '0o0']],
			[[0, ''], [0, '+'], [1, '0o755']],
			[[0, ''], [0, '0o0']],
			[[0, ''], [0, '0o755']],
			[[0, ''], [0, '-'], [1, '0o0']],
			[[0, ''], [0, '-'], [1, '0o755']],
			[[0, ''], [0, '0o7_5_5']],
			[[0, ''], [0, '+'], [1, '0x0']],
			[[0, ''], [0, '+'], [1, '0xFF']],
			[[0, ''], [0, '0x0']],
			[[0, ''], [0, '0xFF']],
			[[0, ''], [0, '-'], [1, '0x0']],
			[[0, ''], [0, '-'], [1, '0xFF']],
			[[0, ''], [0, '0xDEAD_BEEF']],
		]
		expected_floats = [
			[[0, ''], [0, '+'], [1, '0.0']],
			[[0, ''], [0, '+'], [1, '1.0']],
			[[0, ''], [0, '+'], [1, '123.456']],
			[[0, ''], [0, '0.0']],
			[[0, ''], [0, '1.0']],
			[[0, ''], [0, '123.456']],
			[[0, ''], [0, '-'], [1, '0.0']],
			[[0, ''], [0, '-'], [1, '1.0']],
			[[0, ''], [0, '-'], [1, '123.456']],
			[[0, ''], [0, '+'], [1, '.'], [2, '0']],
			[[0, ''], [0, '+'], [1, '.'], [2, '5']],
			[[0, ''], [0, '.'], [1, '0']],
			[[0, ''], [0, '.'], [1, '5']],
			[[0, ''], [0, '-'], [1, '.'], [2, '0']],
			[[0, ''], [0, '-'], [1, '.'], [2, '5']],
			[[0, ''], [0, '+'], [1, '1.']],
			[[0, ''], [0, '+'], [1, '123.']],
			[[0, ''], [0, '1.']],
			[[0, ''], [0, '123.']],
			[[0, ''], [0, '-'], [1, '1.']],
			[[0, ''], [0, '-'], [1, '123.']],
			[[0, ''], [0, '1_000.000_001']],
			[[0, ''], [0, '.'], [1, '123_456']],
			[[0, ''], [0, '123_456.']],
		]
		expected_scientifics = [
			[[0, ''], [0, '+'], [1, '1e0']],
			[[0, ''], [0, '+'], [1, '1e1']],
			[[0, ''], [0, '+'], [1, '1e-1']],
			[[0, ''], [0, '+'], [1, '1E+1']],
			[[0, ''], [0, '1e0']],
			[[0, ''], [0, '1e1']],
			[[0, ''], [0, '1e-1']],
			[[0, ''], [0, '1E+1']],
			[[0, ''], [0, '-'], [1, '1e0']],
			[[0, ''], [0, '-'], [1, '1e1']],
			[[0, ''], [0, '-'], [1, '1e-1']],
			[[0, ''], [0, '-'], [1, '1E+1']],
			[[0, ''], [0, '+'], [1, '1.5e2']],
			[[0, ''], [0, '+'], [1, '.'], [2, '5e2']],
			[[0, ''], [0, '+'], [1, '1.e2']],
			[[0, ''], [0, '1.5e2']],
			[[0, ''], [0, '.'], [1, '5e2']],
			[[0, ''], [0, '1.e2']],
			[[0, ''], [0, '-'], [1, '1.5e2']],
			[[0, ''], [0, '-'], [1, '.'], [2, '5e2']],
			[[0, ''], [0, '-'], [1, '1.e2']],
			[[0, ''], [0, '1_000e3']],
			[[0, ''], [0, '1.234_567e8']],
			[[0, ''], [0, '1_2_3.4_5_6E-7']],
		]
	class invalid_nums:
		ints = [
			# Binary
			"0b", "+0b", "-0b", "0b2", "0b102",
			# Octal
			"0o", "+0o", "-0o", "0o8", "0o9", "0o789",
			# Hex
			"0x", "+0x", "-0x", "0xG", "0xFG",
			# Mixed bases
			"0b0x1", "0o0x1", "0x0o1", "0x0g1",
		]
		floats = [
			# Decimal point only
			".", "+.", "-.",
			# Multiple decimal points
			"1.2.3", "..5", "1..", "..",
			# Bad underscore placement
			"_1.0", "1.0_", "1_.0", "1._0", "1._", "._5", "._0", "1__000.0", "1.0__0",
			# Invalid signs
			"++1.0", "--1.0", "+-1.0", "-+1.0",
			# Non-decimal floats
			"0x1.5", "0b1.0", "0o7.5",
			# Garbage suffixes
			"1.0f", "1.0d", "1.0abc",
		]
		scientifics = [
			# Missing exponent
			"1e", "1E", "+1e", "-1e",
			# Missing exponent digits
			"1e+", "1e-", "1E+", "1E-",
			# Missing mantissa
			"e10", "E10", "+e10", "-e10",
			# Broken decimal/exponent combinations
			".e10", "1.e", "1.5e+", "1.5e-",
			# Multiple exponents
			"1e1e2", "1E1E2", "1e+1e2",
			# Bad underscores
			"_1e10", "1_e10", "1e_10", "1e10_", "1__0e10", "1e1__0", "1.2_e3", "1._2e3",
			# Invalid exponent sign usage
			"1e++2", "1e--2", "1e+-2", "1e-+2",
			# Invalid exponent digits
			"1eA", "1e1A", "1e2.3",
			# Hex/bin/oct with exponent
			"0x1e2", "0b1e2", "0o7e2",
		]
		results_ints = [ [] for _ in ints ] 
		results_floats = [ [] for _ in floats ] 
		results_scis = [ [] for _ in scientifics ] 
		expected_ints = [
			[[0, ''], [0, '0b']],
			[[0, ''], [0, '+'], [1, '0b']],
			[[0, ''], [0, '-'], [1, '0b']],
			[[0, ''], [0, '0b'], [2, '2']],
			[[0, ''], [0, '0b10'], [4, '2']],
			[[0, ''], [0, '0o']],
			[[0, ''], [0, '+'], [1, '0o']],
			[[0, ''], [0, '-'], [1, '0o']],
			[[0, ''], [0, '0o'], [2, '8']],
			[[0, ''], [0, '0o'], [2, '9']],
			[[0, ''], [0, '0o7'], [3, '89']],
			[[0, ''], [0, '0x']],
			[[0, ''], [0, '+'], [1, '0x']],
			[[0, ''], [0, '-'], [1, '0x']],
			[[0, ''], [0, '0x'], [2, 'G']],
			[[0, ''], [0, '0xF'], [3, 'G']],
			[[0, ''], [0, '0b0'], [3, 'x1']],
			[[0, ''], [0, '0o0'], [3, 'x1']],
			[[0, ''], [0, '0x0'], [3, 'o1']],
			[[0, ''], [0, '0x0'], [3, 'g1']],
		]
		expected_floats = [
			[[0, ''], [0, '.']],
			[[0, ''], [0, '+'], [1, '.']],
			[[0, ''], [0, '-'], [1, '.']],
			[[0, ''], [0, '1.2'], [3, '.'], [4, '3']],
			[[0, ''], [0, '.'], [1, '.'], [2, '5']],
			[[0, ''], [0, '1.'], [2, '.']],
			[[0, ''], [0, '.'], [1, '.']],
			[[0, ''], [0, '_1'], [2, '.'], [3, '0']],
			[[0, ''], [0, '1.0_']],
			[[0, ''], [0, '1_.0']],
			[[0, ''], [0, '1._0']],
			[[0, ''], [0, '1._']],
			[[0, ''], [0, '.'], [1, '_5']],
			[[0, ''], [0, '.'], [1, '_0']],
			[[0, ''], [0, '1__000.0']],
			[[0, ''], [0, '1.0__0']],
			[[0, ''], [0, '+'], [1, '+'], [2, '1.0']],
			[[0, ''], [0, '-'], [1, '-'], [2, '1.0']],
			[[0, ''], [0, '+'], [1, '-'], [2, '1.0']],
			[[0, ''], [0, '-'], [1, '+'], [2, '1.0']],
			[[0, ''], [0, '0x1'], [3, '.'], [4, '5']],
			[[0, ''], [0, '0b1'], [3, '.'], [4, '0']],
			[[0, ''], [0, '0o7'], [3, '.'], [4, '5']],
			[[0, ''], [0, '1.0'], [3, 'f']],
			[[0, ''], [0, '1.0'], [3, 'd']],
			[[0, ''], [0, '1.0'], [3, 'abc']],
		]
		expected_scientifics = [
			[[0, ''], [0, '1e']],
			[[0, ''], [0, '1E']],
			[[0, ''], [0, '+'], [1, '1e']],
			[[0, ''], [0, '-'], [1, '1e']],
			[[0, ''], [0, '1e+']],
			[[0, ''], [0, '1e-']],
			[[0, ''], [0, '1E+']],
			[[0, ''], [0, '1E-']],
			[[0, ''], [0, 'e10']],
			[[0, ''], [0, 'E10']],
			[[0, ''], [0, '+'], [1, 'e10']],
			[[0, ''], [0, '-'], [1, 'e10']],
			[[0, ''], [0, '.'], [1, 'e10']],
			[[0, ''], [0, '1.e']],
			[[0, ''], [0, '1.5e+']],
			[[0, ''], [0, '1.5e-']],
			[[0, ''], [0, '1e1'], [3, 'e2']],
			[[0, ''], [0, '1E1'], [3, 'E2']],
			[[0, ''], [0, '1e+1'], [4, 'e2']],
			[[0, ''], [0, '_1e10']],
			[[0, ''], [0, '1_e10']],
			[[0, ''], [0, '1e_10']],
			[[0, ''], [0, '1e10_']],
			[[0, ''], [0, '1__0e10']],
			[[0, ''], [0, '1e1__0']],
			[[0, ''], [0, '1.2_e3']],
			[[0, ''], [0, '1._2e3']],
			[[0, ''], [0, '1e+'], [3, '+'], [4, '2']],
			[[0, ''], [0, '1e-'], [3, '-'], [4, '2']],
			[[0, ''], [0, '1e+'], [3, '-'], [4, '2']],
			[[0, ''], [0, '1e-'], [3, '+'], [4, '2']],
			[[0, ''], [0, '1e'], [2, 'A']],
			[[0, ''], [0, '1e1'], [3, 'A']],
			[[0, ''], [0, '1e2'], [3, '.'], [4, '3']],
			[[0, ''], [0, '0x1e2']],
			[[0, ''], [0, '0b1'], [3, 'e2']],
			[[0, ''], [0, '0o7'], [3, 'e2']],
		]
	class stress_test:
		strings = [
			"a + b + c + d + e + f + g + h + i + j + k + l",
			"""a"b"c'd'e""",
			'1"2"3',
			'f"1"f"2"',
			"@@@$$$%%%^^^&&&",
			"foo...bar",
			".leading . .trailing.",
			",,,;;;:::",
			"()[]{}<>",
			"\"quoted\"",
			"'single-quoted'",
			'''"mix'ed"''',
			"""a""b''c""",
			"x=y+z-1*2/3",
			"1,234,567.89",
			"0xFF 0b1010 0o755",
			"3.14159e-10",
			"NaN INF -INF",
			"🙂😂🔥💯",
			"🏳️‍⚧️🏳️‍🌈🇳🇴",
			"汉字かなカナ한글",
			"é é ê ë",
			"a\u200bb",
			"a\u00a0b",
			"word\u2060word",
			"\u202eabc",
			"\ufeffbom",
			"<< >> == != <= >= && || :: -> =>",
			"---___+++***",
			"123abc abc123",
			"_leading trailing_",
			'f"1"f"2"f"3"',
			'1"2"3"4"5',
			'''abc'def"ghi'jkl''',
			# more quote bullshit
			'""""""',
			"''''''",
			'"""""""',
			"'''''''",
			'r"""',
			"r'''",
			'fr"""',
			'rf"""',
			'""""a',
			"''''",
			'r""""a',
			"f''''",
		]
		results = [[] for _ in strings]
		expected = [
			[[0, ''], [0, 'a'], [2, '+'], [4, 'b'], [6, '+'], [8, 'c'], [10, '+'], [12, 'd'], [14, '+'], [16, 'e'], [18, '+'], [20, 'f'], [22, '+'], [24, 'g'], [26, '+'], [28, 'h'], [30, '+'], [32, 'i'], [34, '+'], [36, 'j'], [38, '+'], [40, 'k'], [42, '+'], [44, 'l']],
			[[0, ''], [0, 'a'], [1, '"b"'], [4, 'c'], [5, "'d'"], [8, 'e']],
			[[0, ''], [0, '1'], [1, '"2"'], [4, '3']],
			[[0, ''], [0, 'f"1"'], [4, 'f"2"']],
			[[0, ''], [0, '@'], [1, '@'], [2, '@'], [3, '$'], [4, '$'], [5, '$'], [6, '%'], [7, '%'], [8, '%'], [9, '^'], [10, '^'], [11, '^'], [12, '&'], [13, '&'], [14, '&']],
			[[0, ''], [0, 'foo'], [3, '.'], [4, '.'], [5, '.'], [6, 'bar']],
			[[0, ''], [0, '.'], [1, 'leading'], [9, '.'], [11, '.'], [12, 'trailing'], [20, '.']],
			[[0, ''], [0, ','], [1, ','], [2, ','], [3, ';'], [4, ';'], [5, ';'], [6, ':'], [7, ':'], [8, ':']],
			[[0, ''], [0, '()'], [2, '['], [3, ']'], [4, '{'], [5, '}'], [6, '<'], [7, '>']],
			[[0, ''], [0, '"quoted"']],
			[[0, ''], [0, "'single-quoted'"]],
			[[0, ''], [0, '"mix\'ed"']],
			[[0, ''], [0, 'a'], [1, '""'], [3, "b''"], [6, 'c']],
			[[0, ''], [0, 'x'], [1, '='], [2, 'y'], [3, '+'], [4, 'z'], [5, '-'], [6, '1'], [7, '*'], [8, '2'], [9, '/'], [10, '3']],
			[[0, ''], [0, '1'], [1, ','], [2, '234'], [5, ','], [6, '567.89']],
			[[0, ''], [0, '0xFF'], [5, '0b1010'], [12, '0o755']],
			[[0, ''], [0, '3.14159e-10']],
			[[0, ''], [0, 'NaN'], [4, 'INF'], [8, '-'], [9, 'INF']],
			# TODO: update expectations for tokenizer failures
			[[0, ''], [0, '¤( ´🙂´ )¤'], [1, '¤( ´😂´ )¤'], [2, '¤( ´🔥´ )¤'], [3, '¤( ´💯´ )¤']],
            [[0, ''], [0, '¤( ´🏳´ )¤'], [1, '¤( ´️´ )¤'], [2, '¤( ´\u200d´ )¤'], [3, '¤( ´⚧´ )¤'], [4, '¤( ´️´ )¤'], [5, '¤( ´🏳´ )¤'], [6, '¤( ´️´ )¤'], [7, '¤( ´\u200d´ )¤'], [8, '¤( ´🌈´ )¤'], [9, '¤( ´🇳´ )¤'], [10, '¤( ´🇴´ )¤']],
            #? actually correct for the unicode grapheme cluster. see below:
            #* | Code point | Unicode name                               |
            #* | ---------- | ------------------------------------------ |
            #* | 🏳         | U+1F3F3 WAVING FLAG                        |
            #* | ️          | U+FE0F VARIATION SELECTOR-16               |
            #* | \\u200d    | U+200D ZERO WIDTH JOINER                   |
            #* | ⚧          | U+26A7 TRANSGENDER SYMBOL                  |
            #* | ️          | U+FE0F VARIATION SELECTOR-16               |
            #* | 🏳         | U+1F3F3 WAVING FLAG                        |
            #* | ️          | U+FE0F VARIATION SELECTOR-16               |
            #* | \\u200d    | U+200D ZERO WIDTH JOINER                   |
            #* | 🌈         | U+1F308 RAINBOW                            |
            #* | 🇳         | U+1F1F3 REGIONAL INDICATOR SYMBOL LETTER N |
            #* | 🇴         | U+1F1F4 REGIONAL INDICATOR SYMBOL LETTER O |
            [[0, ''], [0, '¤( ´汉´ )¤'], [1, '¤( ´字´ )¤'], [2, '¤( ´か´ )¤'], [3, '¤( ´な´ )¤'], [4, '¤( ´カ´ )¤'], [5, '¤( ´ナ´ )¤'], [6, '¤( ´한´ )¤'], [7, '¤( ´글´ )¤']],
            [[0, ''], [0, 'e'], [1, '¤( ´́´ )¤'], [3, '¤( ´é´ )¤'], [5, '¤( ´ê´ )¤'], [7, '¤( ´ë´ )¤']],
            [[0, ''], [0, 'a'], [1, '¤( ´\u200b´ )¤'], [2, 'b']],
            [[0, ''], [0, 'a'], [2, 'b']],
            [[0, ''], [0, 'word'], [4, '¤( ´\u2060´ )¤'], [5, 'word']],
            [[0, ''], [0, '¤( ´\u202e´ )¤'], [1, 'abc']],
            [[0, ''], [0, '¤( ´\ufeff´ )¤'], [1, 'bom']],
			[[0, ''], [0, '<<'], [3, '>>'], [6, '=='], [9, '!='], [12, '<='], [15, '>='], [18, '&'], [19, '&'], [21, '|'], [22, '|'], [24, ':'], [25, ':'], [27, '->'], [30, '='], [31, '>']],
			[[0, ''], [0, '-'], [1, '-'], [2, '-'], [3, '___'], [6, '+'], [7, '+'], [8, '+'], [9, '**'], [11, '*']],
			[[0, ''], [0, '123'], [3, 'abc'], [7, 'abc123']],
			[[0, ''], [0, '_leading'], [9, 'trailing_']],
			[[0, ''], [0, 'f"1"'], [4, 'f"2"'], [8, 'f"3"']],
			[[0, ''], [0, '1'], [1, '"2"'], [4, '3'], [5, '"4"'], [8, '5']],
			[[0, ''], [0, 'abc'], [3, '\'def"ghi\''], [12, 'jkl']],
			[[0, ''], [0, '""""""']],
			[[0, ''], [0, "''''''"]],
			[[0, ''], [0, '""""""'], [6, '"']],
			[[0, ''], [0, "''''''"], [6, "'"]],
			[[0, ''], [0, 'r"""']],
			[[0, ''], [0, "r'''"]],
			[[0, ''], [0, 'fr"""']],
			[[0, ''], [0, 'rf"""']],
			[[0, ''], [0, '""""a']],
			[[0, ''], [0, "''''"]],
			[[0, ''], [0, 'r""""a']],
			[[0, ''], [0, "f''''"]],
		]
	class realistic:
		string = """__future__:annotations?fetch;asyncio?fetch;dataclasses:dataclass?fetch;typing:Callable,Optional,TypeAlias?fetch;TypeAlias:Number=int|float;{{{f"calling {fn.__name__}"?print();*args,**kwargs?fn()?return}<-*args,**kwargs<-wrapped<-def;wrapped?return}<-Callable[...,Number]?fn<-tracer->Callable[...,Number]<-def{int:x;None?str|None:name{self.name|anonymous?return}<-self<-method->str<-def{tuple:a,b?match{(a,b)~0=result*~(x,y)~x>y~x-y=result*~(x,y)~x+y=result}{@*2}<-v<-lambda?fn;result?fn()?direct;self.method()?bound;-direct++result?value;value*3//2%5?value;value**2?value;value&7|2^1?value;value<<=1;value~1?value;{bound~value*~0?}?return}*$e*?$e==ZeroDivisionError~-1?return;$e==Exception~-2?return}<-self,int:a,int:b<-calc->Number<-def<-@tracer;{0?asyncio.sleep()?await;self.x,5?self.calc()?return}<-self<-async_calc->int<-def<-async}<-Demo<-class<-@dataclass"""
		result = []
		expected = [
			[0, ''], # parent node
			[0, '__future__'], [10, ':'], [11, 'annotations'], [22, '?'], [23, 'fetch'], [28, ';'], [29, 'asyncio'], [36, '?'], [37, 'fetch'],
			[42, ';'], [43, 'dataclasses'], [54, ':'], [55, 'dataclass'], [64, '?'], [65, 'fetch'], [70, ';'], [71, 'typing'], [77, ':'],
			[78, 'Callable'], [86, ','], [87, 'Optional'], [95, ','], [96, 'TypeAlias'], [105, '?'], [106, 'fetch'], [111, ';'], [112, 'TypeAlias'],
			[121, ':'], [122, 'Number'], [128, '='], [129, 'int'], [132, '|'], [133, 'float'], [138, ';'], [139, '{'], [140, '{'], [141, '{'],
			[142, 'f"calling {fn.__name__}"'], [166, '?'], [167, 'print'], [172, '()'], [174, ';'], [175, '*args'], [180, ','], [181, '**'],
			[183, 'kwargs'], [189, '?'], [190, 'fn'], [192, '()'], [194, '?'], [195, 'return'], [201, '}'], [202, '<-'], [204, '*args'], [209, ','],
			[210, '**'], [212, 'kwargs'], [218, '<-'], [220, 'wrapped'], [227, '<-'], [229, 'def'], [232, ';'], [233, 'wrapped'], [240, '?'],
			[241, 'return'], [247, '}'], [248, '<-'], [250, 'Callable'], [258, '['], [259, '.'], [260, '.'], [261, '.'], [262, ','], [263, 'Number'],
			[269, ']'], [270, '?'], [271, 'fn'], [273, '<-'], [275, 'tracer'], [281, '->'], [283, 'Callable'], [291, '['], [292, '.'], [293, '.'],
			[294, '.'], [295, ','], [296, 'Number'], [302, ']'], [303, '<-'], [305, 'def'], [308, '{'], [309, 'int'], [312, ':'], [313, 'x'], [314, ';'],
			[315, 'None'], [319, '?'], [320, 'str'], [323, '|'], [324, 'None'], [328, ':'], [329, 'name'], [333, '{'], [334, 'self'], [338, '.'],
			[339, 'name'], [343, '|'], [344, 'anonymous'], [353, '?'], [354, 'return'], [360, '}'], [361, '<-'], [363, 'self'], [367, '<-'], [369, 'method'],
			[375, '->'], [377, 'str'], [380, '<-'], [382, 'def'], [385, '{'], [386, 'tuple'], [391, ':'], [392, 'a'], [393, ','], [394, 'b'], [395, '?'],
			[396, 'match'], [401, '{'], [402, '('], [403, 'a'], [404, ','], [405, 'b'], [406, ')'], [407, '~'], [408, '0'], [409, '='], [410, 'result'],
			[416, '*~'], [418, '('], [419, 'x'], [420, ','], [421, 'y'], [422, ')'], [423, '~'], [424, 'x'], [425, '>'], [426, 'y'], [427, '~'],
			[428, 'x'], [429, '-'], [430, 'y'], [431, '='], [432, 'result'], [438, '*~'], [440, '('], [441, 'x'], [442, ','], [443, 'y'], [444, ')'],
			[445, '~'], [446, 'x'], [447, '+'], [448, 'y'], [449, '='], [450, 'result'], [456, '}'], [457, '{'], [458, '@'], [459, '*'], [460, '2'],
			[461, '}'], [462, '<-'], [464, 'v'], [465, '<-'], [467, 'lambda'], [473, '?'], [474, 'fn'], [476, ';'], [477, 'result'], [483, '?'], [484, 'fn'],
			[486, '()'], [488, '?'], [489, 'direct'], [495, ';'], [496, 'self'], [500, '.'], [501, 'method'], [507, '()'], [509, '?'], [510, 'bound'],
			[515, ';'], [516, '-'], [517, 'direct'], [523, '+'], [524, '+'], [525, 'result'], [531, '?'], [532, 'value'], [537, ';'], [538, 'value'],
			[543, '*'], [544, '3'], [545, '//'], [547, '2'], [548, '%'], [549, '5'], [550, '?'], [551, 'value'], [556, ';'], [557, 'value'], [562, '**'],
			[564, '2'], [565, '?'], [566, 'value'], [571, ';'], [572, 'value'], [577, '&'], [578, '7'], [579, '|'], [580, '2'], [581, '^'], [582, '1'],
			[583, '?'], [584, 'value'], [589, ';'], [590, 'value'], [595, '<<='], [598, '1'], [599, ';'], [600, 'value'], [605, '~'], [606, '1'], [607, '?'],
			[608, 'value'], [613, ';'], [614, '{'], [615, 'bound'], [620, '~'], [621, 'value'], [626, '*~'], [628, '0'], [629, '?'], [630, '}'], [631, '?'],
			[632, 'return'], [638, '}'], [639, '*$e'], [642, '*?'], [644, '$e'], [646, '=='], [648, 'ZeroDivisionError'], [665, '~'], [666, '-'], [667, '1'],
			[668, '?'], [669, 'return'], [675, ';'], [676, '$e'], [678, '=='], [680, 'Exception'], [689, '~'], [690, '-'], [691, '2'], [692, '?'],
			[693, 'return'], [699, '}'], [700, '<-'], [702, 'self'], [706, ','], [707, 'int'], [710, ':'], [711, 'a'], [712, ','], [713, 'int'], [716, ':'],
			[717, 'b'], [718, '<-'], [720, 'calc'], [724, '->'], [726, 'Number'], [732, '<-'], [734, 'def'], [737, '<-'], [739, '@'], [740, 'tracer'], [746, ';'],
			[747, '{'], [748, '0'], [749, '?'], [750, 'asyncio'], [757, '.'], [758, 'sleep'], [763, '()'], [765, '?'], [766, 'await'], [771, ';'],
			[772, 'self'], [776, '.'], [777, 'x'], [778, ','], [779, '5'], [780, '?'], [781, 'self'], [785, '.'], [786, 'calc'], [790, '()'], [792, '?'],
			[793, 'return'], [799, '}'], [800, '<-'], [802, 'self'], [806, '<-'], [808, 'async_calc'], [818, '->'], [820, 'int'], [823, '<-'], [825, 'def'],
			[828, '<-'], [830, 'async'], [835, '}'], [836, '<-'], [838, 'Demo'], [842, '<-'], [844, 'class'], [849, '<-'], [851, '@'], [852, 'dataclass'],
		]
	def basic(self):
		for i in range(len(self.base.strings)):
			self.base.results[i] = tokenize_str(self.base.strings[i]).collect_entries(meta_field=False) # meta info isnt available/relevant in token list anyways
			self.assertListEqual(self.base.expected[i], self.base.results[i])
		if modes.showmode:
			if modes.verbmode: print("\n")
			for i in self.base.results: print(i)
	def vnums(self):
		def ints():
			for i in range(len(self.valid_nums.ints)):
				self.valid_nums.results_ints[i] = tokenize_str(self.valid_nums.ints[i]).collect_entries(meta_field=False)
				self.assertListEqual(self.valid_nums.expected_ints[i], self.valid_nums.results_ints[i])
			if modes.showmode:
				if modes.verbmode: print("\n")
				for i in self.valid_nums.results_ints: print(i)
		def floats():
			for i in range(len(self.valid_nums.floats)):
				self.valid_nums.results_floats[i] = tokenize_str(self.valid_nums.floats[i]).collect_entries(meta_field=False)
				self.assertListEqual(self.valid_nums.expected_floats[i], self.valid_nums.results_floats[i])
			if modes.showmode:
				if modes.verbmode: print("\n")
				for i in self.valid_nums.results_floats: print(i)
		def scientifics():
			for i in range(len(self.valid_nums.scientifics)):
				self.valid_nums.results_scis[i] = tokenize_str(self.valid_nums.scientifics[i]).collect_entries(meta_field=False)
				self.assertListEqual(self.valid_nums.expected_scientifics[i], self.valid_nums.results_scis[i])
			if modes.showmode:
				if modes.verbmode: print("\n")
				for i in self.valid_nums.results_scis: print(i)
		ints(); floats(); scientifics() 
	def inums(self):
		def ints():
			for i in range(len(self.invalid_nums.ints)):
				self.invalid_nums.results_ints[i] = tokenize_str(self.invalid_nums.ints[i]).collect_entries(meta_field=False)
				self.assertListEqual(self.invalid_nums.expected_ints[i], self.invalid_nums.results_ints[i])
			if modes.showmode:
				if modes.verbmode: print("\n")
				for i in self.invalid_nums.results_ints: print(i)
		def floats():
			for i in range(len(self.invalid_nums.floats)):
				self.invalid_nums.results_floats[i] = tokenize_str(self.invalid_nums.floats[i]).collect_entries(meta_field=False)
				self.assertListEqual(self.invalid_nums.expected_floats[i], self.invalid_nums.results_floats[i])
			if modes.showmode:
				if modes.verbmode: print("\n")
				for i in self.invalid_nums.results_floats: print(i)
		def scientifics():
			for i in range(len(self.invalid_nums.scientifics)):
				self.invalid_nums.results_scis[i] = tokenize_str(self.invalid_nums.scientifics[i]).collect_entries(meta_field=False)
				self.assertListEqual(self.invalid_nums.expected_scientifics[i], self.invalid_nums.results_scis[i])
			if modes.showmode:
				if modes.verbmode: print("\n")
				for i in self.invalid_nums.results_scis: print(i)
		ints(); floats(); scientifics() 
	def stress(self):
		for i in range(len(self.stress_test.strings)):
			self.stress_test.results[i] = tokenize_str(self.stress_test.strings[i]).collect_entries(meta_field=False)
			self.assertListEqual(self.stress_test.expected[i], self.stress_test.results[i])
		if modes.showmode:
			if modes.verbmode: print("\n")
			for i in self.stress_test.results: print(i)
	def realistic_input(self):
		self.maxDiff = 4000
		self.realistic.result = tokenize_str(self.realistic.string).collect_entries(meta_field=False)
		self.assertListEqual(self.realistic.expected, self.realistic.result)
		if modes.showmode:
			if modes.verbmode: print("\n")
			print(self.realistic.result)

@test
class Display_Types(unittest.TestCase):
	class ast_d:
		#? tokens
		t_pos1 = 0; t_pos2 = 0; t_pos3 = 0
		t_value = "TESTING_TESTING"
		t_type = entry_types.Token
		t_subentry = t_node = AST(t_pos1, t_value, t_type)
		t_node = AST(t_pos1, t_value, t_type)
		t_node.add_subentry(t_subentry)
		t_node.add_subentry(t_subentry)
		t_node.add_issue(NohtyPError.NohtyPTokenizerSyntaxError())
		#? lexical
		l_pos1 = 0; l_pos2 = 0; l_pos3 = 0
		l_value = "@"
		l_type = entry_types.Lexical
		l_class = classes.Lexer_Known.nohtyP_specific.SYMBOL_AT
		l_lang = langs.NOHTYP
		l_subentry = l_node = AST(t_pos1, t_value, l_type, language=l_lang, classification=l_class)
		l_node = AST(t_pos1, t_value, l_type, language=l_lang, classification=l_class)
		l_node.add_subentry(l_subentry)
		l_node.add_subentry(l_subentry)
		l_node.add_issue(NohtyPError.NohtyPLexerSyntaxError())
		#? parsed
		p_pos1 = 0; p_pos2 = 0; p_pos3 = 0
		p_value = "[1:2]"
		p_type = entry_types.ASTForm
		p_class = classes.AST_Known.SLICE
		p_lang = langs.PYTHON
		p_subentry = p_node = AST(t_pos1, t_value, l_type, language=p_lang, classification=l_class)
		p_node = AST(t_pos1, t_value, l_type, language=p_lang, classification=l_class)
		p_node.add_subentry(p_subentry)
		p_node.add_subentry(p_subentry)
		p_node.add_issue(NohtyPError.NohtyPParserSyntaxError())
	class expectations:
		... # TODO: add check values
	def display_ast(self):
		if modes.showmode or not modes.quietmode:
			print(self.ast_d.t_node)
			print(self.ast_d.l_node)
			print(self.ast_d.p_node)
			print(self.ast_d.t_node.__repr__())
			print(self.ast_d.l_node.__repr__())
			print(self.ast_d.p_node.__repr__())
		self.assertTrue(self.lex.ls != None)

@test
class Lexer(unittest.TestCase):
	class input_data:
		token_data: list[TokenSeries] = [tokenize_str(s) for s in Tokenizer.stress_test.strings]
		token_data_los: list[LexObjectSeries] = [] # given data below bc it depends on token_data
		expected_los_data: list[list[list[str]]] = [
			[
				["NOHTYP", "BAREWORD", 'a'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'b'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'c'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'd'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'e'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'f'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'g'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'h'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'i'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'j'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'k'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'l'],
			],[
				["NOHTYP", "BAREWORD", 'a'],
				["PYTHON", "STR", '"b"'],
				["NOHTYP", "BAREWORD", 'c'],
				["PYTHON", "STR", "'d'"],
				["NOHTYP", "BAREWORD", 'e'],
			],[
				["PYTHON", "INT", '1'],
				["PYTHON", "STR", '"2"'],
				["PYTHON", "INT", '3'],
			],[
				["PYTHON", "STR", 'f"1"'],
				["PYTHON", "STR", 'f"2"'],
			],[
				["NOHTYP", "SYMBOL_AT", '@'],
				["NOHTYP", "SYMBOL_AT", '@'],
				["NOHTYP", "SYMBOL_AT", '@'],
				["GENERIC", "UNKNOWN", '$'],
				["GENERIC", "UNKNOWN", '$'],
				["GENERIC", "UNKNOWN", '$'],
				["PYTHON", "OP", '%'],
				["PYTHON", "OP", '%'],
				["PYTHON", "OP", '%'],
				["PYTHON", "BITOP", '^'],
				["PYTHON", "BITOP", '^'],
				["PYTHON", "BITOP", '^'],
				["PYTHON", "BITOP", '&'],
				["PYTHON", "BITOP", '&'],
				["PYTHON", "BITOP", '&'],
			],[
				["NOHTYP", "BAREWORD", 'foo'],
				["PYTHON", "DOT", '.'],
				["PYTHON", "DOT", '.'],
				["PYTHON", "DOT", '.'],
				["NOHTYP", "BAREWORD", 'bar'],
			],[
				["PYTHON", "DOT", '.'],
				["NOHTYP", "BAREWORD", 'leading'],
				["PYTHON", "DOT", '.'],
				["PYTHON", "DOT", '.'],
				["NOHTYP", "BAREWORD", 'trailing'],
				["PYTHON", "DOT", '.'],
			],[
				["PYTHON", "COMMA", ','],
				["PYTHON", "COMMA", ','],
				["PYTHON", "COMMA", ','],
				["NOHTYP", "SEMICOLON", ';'],
				["NOHTYP", "SEMICOLON", ';'],
				["NOHTYP", "SEMICOLON", ';'],
				["PYTHON", "COLON", ':'],
				["PYTHON", "COLON", ':'],
				["PYTHON", "COLON", ':'],
			],[
				["PYTHON", "CALL", '()'],
				["NOHTYP", "BRACKET_LEFT", '['],
				["NOHTYP", "BRACKET_RIGHT", ']'],
				["NOHTYP", "CBRACKET_LEFT", '{'],
				["NOHTYP", "CBRACKET_RIGHT", '}'],
				["PYTHON", "OP", '<'],
				["PYTHON", "OP", '>'],
			],[
				["PYTHON", "STR", '"quoted"'],
			],[
				["PYTHON", "STR", "'single-quoted'"],
			],[
				["PYTHON", "STR", '''"mix'ed"'''],
			],[
				["NOHTYP", "BAREWORD", 'a'],
				["PYTHON", "STR", '""'],
				["PYTHON", "STR", "b''"],
				["NOHTYP", "BAREWORD", 'c'],
			],[
				["NOHTYP", "BAREWORD", 'x'],
				["NOHTYP", "ASS_EQ", '='],
				["NOHTYP", "BAREWORD", 'y'],
				["PYTHON", "OP", '+'],
				["NOHTYP", "BAREWORD", 'z'],
				["PYTHON", "OP", '-'],
				["PYTHON", "INT", '1'],
				["PYTHON", "OP", '*'],
				["PYTHON", "INT", '2'],
				["PYTHON", "OP", '/'],
				["PYTHON", "INT", '3'],
			],[
				["PYTHON", "INT", '1'],
				["PYTHON", "COMMA", ','],
				["PYTHON", "INT", '234'],
				["PYTHON", "COMMA", ','],
				["PYTHON", "FLOAT", '567.89'],
			],[
				["PYTHON", "INT", '0xFF'],
				["PYTHON", "INT", '0b1010'],
				["PYTHON", "INT", '0o755'],
			],[
				["PYTHON", "FLOAT", '3.14159e-10'],
			],[
				["NOHTYP", "BAREWORD", 'NaN'],
				["NOHTYP", "BAREWORD", 'INF'],
				["PYTHON", "OP", '-'],
				["NOHTYP", "BAREWORD", 'INF'],
			],[
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🙂)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(😂)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🔥)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(💯)'],
			],[
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🏳)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(️)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(‍)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(⚧)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(️)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🏳)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(️)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(‍)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🌈)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🇳)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(🇴)'],
			],[
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(汉)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(字)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(か)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(な)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(カ)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(ナ)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(한)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(글)'],
			],[
				["NOHTYP", "BAREWORD", 'e'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(́)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(é)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(ê)'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(ë)'],
			],[
				["NOHTYP", "BAREWORD", 'a'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(​)'],
				["NOHTYP", "BAREWORD", 'b'],
			],[
				["NOHTYP", "BAREWORD", 'a'],
				["NOHTYP", "BAREWORD", 'b'],
			],[
				["NOHTYP", "BAREWORD", 'word'],
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(⁠)'],
				["NOHTYP", "BAREWORD", 'word'],
			],[
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(‮)'],
				["NOHTYP", "BAREWORD", 'abc'],
			],[
				["GENERIC", "TOKENIZER_FAIL", '¤__NOHTYP_NOT_TOKENIZABLE__¤(\ufeff)'],
				["NOHTYP", "BAREWORD", 'bom'],
			],[
				["PYTHON", "OP", '<<'],
				["PYTHON", "OP", '>>'],
				["NOHTYP", "ASS_EQ", '=='],
				["PYTHON", "OP", '!='],
				["PYTHON", "OP", '<='],
				["PYTHON", "OP", '>='],
				["PYTHON", "BITOP", '&'],
				["PYTHON", "BITOP", '&'],
				["PYTHON", "BITOP", '|'],
				["PYTHON", "BITOP", '|'],
				["PYTHON", "COLON", ':'],
				["PYTHON", "COLON", ':'],
				["NOHTYP", "ARROW_RIGHT", '->'],
				["NOHTYP", "ASS_EQ", '='],
				["PYTHON", "OP", '>'],
			],[
				["PYTHON", "OP", '-'],
				["PYTHON", "OP", '-'],
				["PYTHON", "OP", '-'],
				["NOHTYP", "BAREWORD", '___'],
				["PYTHON", "OP", '+'],
				["PYTHON", "OP", '+'],
				["PYTHON", "OP", '+'],
				["PYTHON", "OP", '**'],
				["PYTHON", "OP", '*'],
			],[
				["PYTHON", "INT", '123'],
				["NOHTYP", "BAREWORD", 'abc'],
				["NOHTYP", "BAREWORD", 'abc123'],
			],[
				["NOHTYP", "BAREWORD", '_leading'],
				["NOHTYP", "BAREWORD", 'trailing_'],
			],[
				["PYTHON", "STR", 'f"1"'],
				["PYTHON", "STR", 'f"2"'],
				["PYTHON", "STR", 'f"3"'],
			],[
				["PYTHON", "INT", '1'],
				["PYTHON", "STR", '"2"'],
				["PYTHON", "INT", '3'],
				["PYTHON", "STR", '"4"'],
				["PYTHON", "INT", '5'],
			],[
				["NOHTYP", "BAREWORD", 'abc'],
				["PYTHON", "STR", """'def"ghi'"""],
				["NOHTYP", "BAREWORD", 'jkl'],
			],[
				["PYTHON", "STR", '""""""'],
			],[
				["PYTHON", "STR", "''''''"],
			],[
				["PYTHON", "STR", '""""""'],
				["GENERIC", "UNKNOWN", '"'],
			],[
				["PYTHON", "STR", "''''''"],
				["GENERIC", "UNKNOWN", "'"],
			],[
				["GENERIC", "UNKNOWN", 'r"""'],
			],[
				["GENERIC", "UNKNOWN", "r'''"],
			],[
				["GENERIC", "UNKNOWN", 'fr"""'],
			],[
				["GENERIC", "UNKNOWN", 'rf"""'],
			],[
				["GENERIC", "UNKNOWN", '""""a'],
			],[
				["GENERIC", "UNKNOWN", "''''"],
			],[
				["GENERIC", "UNKNOWN", 'r""""a'],
			],[
				["GENERIC", "UNKNOWN", "f''''"],
				]
			]
	#  define token_data_los
	input_data.token_data_los = [ Identify.identify_series(series) for series in input_data.token_data ]
	def identify(self):
		# correct identification of strings
		for index in range(len(self.input_data.token_data_los)):
			res: LexObjectSeries = self.input_data.token_data_los[index]
			res_ls: list[list[str, str, str]] = res.format_list(False)
			if modes.showmode:
				if modes.verbmode: print("\n")
				print(res)
				(fails, failed, fcount) = Identify.has_error_los(res)
				if failed:
					print(f"Failure observed:\n\tCount: {fcount}\n\t{fails}")
			self.assertListEqual(self.input_data.expected_los_data[index], res_ls)
	def position_preservation(self):
		# test if positions are preserved when converting from tokenseries to lexobjectseries
		for index in range(len(self.input_data.token_data)):
			token_positions: list[int] = self.input_data.token_data[index]._positions_only()
			los_positions: list[int] = [ lexobj.position() for lexobj in self.input_data.token_data_los[index] ]
			self.assertListEqual(token_positions, los_positions)

if __name__ == "__main__":
	args = argv
	if len(args) >= 2:
		if args[1] == "v":
			modes.verbmode = True
			args.pop(1)
		elif args[1] == "q":
			modes.quietmode = True
			args.pop(1)
	if len(args) >= 2:
		if args[1] == "s":
			modes.showmode = True
			args.pop(1)
	unittest.main(
		argv=args,
		verbosity = 0 if modes.quietmode else 2 if modes.verbmode else 1,
		defaultTest=[
			"Tokenizer.basic",
			"Tokenizer.vnums",
			"Tokenizer.inums",
			"Tokenizer.stress",
			"Tokenizer.realistic_input",
			# "Display_Types.display_lex",
			"Lexer.identify",
			"Lexer.position_preservation",
		]
	)
