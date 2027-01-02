# nohtyP Syntax Specification  

Superset of Python designed to transpile into standard python.  

Version: 0.0.1-beta  

File Extension: .yp  
*nohtyP* source code files.  

Design Python version: 3.10+  
*Due to support for `match` statements: see [PEP-634](https://peps.python.org/pep-0634/)*  

## Table of Contents  

- [Undecided syntax](#undecided-syntax)
- [Optional features](#optional-features)
- [Core principles](#core-principles)
- [Lexer rules](#lexer-rules)
- [Bareword Resolution](#bareword-resolution)
- [Token separation](#token-separation)
- [Supported whitespace](#supported-whitespace)
- [Precendence layering and priority](#precendence-layering-and-priority)
- [{} Semantics](#-semantics)
- [Real world compression](#real-world-compression)
- [Operators(left-to-right precedence)](#operatorsleft-to-right-precedence)
- [Syntax by category](#syntax-by-category)
- [Flow operator](#flow-operator)
- [Assignment](#assignment)
- [Composite literals](#composite-literals)
- [Namespace-scoped bareword resolution](#namespace-scoped-bareword-resolution)
- [Control flow](#control-flow)
- [Functions(reversed declaration)](#functionsreversed-declaration)
  - [Rules for functions](#rules-for-functions)
  - [Function calls and argument passage](#function-calls-and-argument-passage)
- [Classes(reversed declaration)](#classesreversed-declaration)
  - [Rules for classes](#rules-for-classes)
  - [Example](#example)
- [Scope, Frames, and Error handling (\* family)](#scope-frames-and-error-handling--family)
  - [Scope and frame definition](#scope-and-frame-definition)
  - [Operation - \*$name and \*?](#operation---name-and-)
  - [Global error mode ( `set` )](#global-error-mode--set-)
- [Meta actions](#meta-actions)
- [Optional intercompatibility with standard python](#optional-intercompatibility-with-standard-python)
- [Compression examples](#compression-examples)
- [Whitespace agnostic parsing example](#whitespace-agnostic-parsing-example)
- [Runtime](#runtime)

## Undecided syntax  

- With/open  
- Async (partially)

## Optional features  

- Interoperability with standard Python  

## Core principles

1. Whitespace is lexically irrelevant - newlines, tabs, spaces are cosmetic only  
2. Semicolons (;) separate statements - ONLY hard delimiter  
3. Strict left-to-right evaluation within statements  
4. New operators extend flow without breaking Python semantics  
5. Barewords implicitly evaluate as strings unless shadowed by an in-scope variable, builtin, known type, or other namespace object.  

## Lexer rules

Whitespace (spaces/tabs/newlines) = token separation only, never syntax  

```txt
h h           -> ("h", "h")
h, h          -> ("h", "h")  (comma or whitespace = separator)
h,h           -> ("h", "h")
"h,",h        -> ("h,", "h")
"h","h"       -> ("h", "h")
```

RULE: Comma separates ONLY if surrounded by whitespace on at least one side  

Special tokens:  
@ - iteration variable (current item in for loops / comprehensions)  

### Bareword Resolution  

Unquoted identifiers (barewords) are parsed as string literals *unless*:  

1. A variable with that name exists in local or global scope,  
2. The name matches a builtin or imported type,  
3. It appears in a syntactic context where a keyword or known symbol is required.  

If none of these conditions are met, the bareword is treated as `"bareword"`.  

Examples:  

```yp
count = 5
world ? print()       -> print("world")
count ? print()       -> print(count)
int ? print()         -> print(<class 'int'>)
```

Barewords have to follow this regex:

```regex
^(?![0-9])\w+$
```

Which expands to the entire symbol being:

1. First character is alphabetical or an underscore '\_'  
    *Valid characters:*  
    *a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z \_*  
2. All following characters are alphanumericals or an underscore '\_'  
    *Valid characters:*  
    *a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 0 1 2 3 4 5 6 7 8 9 \_*  
3. The entire symbol is at least one character long  

Lexers MAY issue warnings when a bareword string appears in ambiguous positions (e.g., where an expression, not a literal, is expected).  

### Token separation  

Token separation is supported either through brackets `{}()`, whitespace, commas, or colons.  

Colon is, however, exclusively for type declarations, imports and dictionaries.  
This may change in later specification versions.  

Since python will natively consider values in brackets to be dictionaries or tuples, nohtyP will assume a tuple-type for unlabeled containers.  
Thus `(1,2)` is the same as `1 2` and dictionaries, sets, and lists require a type declaration like this:  

```yp
set: (1,2) #? nums
```

whilst tuples can get away with nothing:  

```yp
6 9 #? nums
```

This allows using zero whitespace in scripts :3  
This also means no operator characters can be used in most contexts;  
But thats a small loss for this being syntactically valid:  

```yp
10?range()?~{@%2~@*2?str()?}=*:res?print()
```

which is equivalent to this:  

```py
res: tuple[str] = []
for num in range(10):
    if num % 2:
        res += str( num * 2 )
print(res)

#* or:

res :tuple[str] = [str(num * 2) for num in range(10) if num % 2]
print(res)
```

### Supported whitespace  

| Name                      | Escape   | Python shorthand |
|:--------------------------|:---------|:-----------------|
| Space                     | `\u0020` | `" "`            |
| Tab                       | `\u0009` | `\t`             |
| Line Feed                 | `\u000A` | `\n`             |
| Vertical Tab              | `\u000B` | `\v`             |
| Form Feed                 | `\u000C` | `\f`             |
| Carriage Return           | `\u000D` | `\r`             |
| File Separator            | `\u001C` |                  |
| Group Separator           | `\u001D` |                  |
| Record Separator          | `\u001E` |                  |
| Unit Separator            | `\u001F` |                  |
| Next Line                 | `\u0085` |                  |
| No-Break Space            | `\u00A0` |                  |
| Ogham Space Mark          | `\u1680` |                  |
| En Quad                   | `\u2000` |                  |
| Em Quad                   | `\u2001` |                  |
| En Space                  | `\u2002` |                  |
| Em Space                  | `\u2003` |                  |
| Three-Per-Em Space        | `\u2004` |                  |
| Four-Per-Em Space         | `\u2005` |                  |
| Six-Per-Em Space          | `\u2006` |                  |
| Figure Space              | `\u2007` |                  |
| Punctuation Space         | `\u2008` |                  |
| Thin Space                | `\u2009` |                  |
| Hair Space                | `\u200A` |                  |
| Line Separator            | `\u2028` |                  |
| Paragraph Separator       | `\u2029` |                  |
| Narrow No-Break Space     | `\u202F` |                  |
| Medium Mathematical Space | `\u205F` |                  |
| Ideographic Space         | `\u3000` |                  |

In Python:  

```py
whitespace: str = " \t\n\v\f\r\u001C\u001D\u001E\u001F\u0085\u00A0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200A\u2028\u2029\u202F\u205F\u3000"

string_token in whitespace
__import__('re').match(r"\s", string_token)
__import__('re').match(f"{"|".join(whitespace.split(''))}", string_token)
```

## Precendence layering and priority  

! Subject to review !  

| Layer | Operators                | Scope                   | Example -> Desugaring                                    |
|:------|:-------------------------|:------------------------|:---------------------------------------------------------|
| 1     | () [] . \*\*             | Python atoms/access     | lst\[0]                                                  |
| 2     | \* / // % + - << >> etc. | All Python binary/unary | 2 \*\* 3 \* 4 // 2 -> ((2 \*\* 3) \* 4) // 2             |
| 3     | Comparisons == in and or | Python logic            | x > 5 and y == 3                                         |
| 4     | {} blocks                | nohtyP execution        | {x?print()}                                              |
| 5     | ? =? ~ \*~ \*$ \*? #?    | nohtyP flow             | x \* 2 ? print() \*~ y -> if print(x \* 2) else y        |
| 6     | ;                        | Statement boundary      | a?b; c?d                                                 |

### {} Semantics  

- Executes statements until ;  
- If the block ends with a `?` flow operator, pipes the last value out  
- Otherwise returns None (like Python bare block)  
- REQUIRES terminal flow op for chainable results  

Example:   

```yp  
{ x > 0 ~ "pos" *~ "neg" ? } ? print()      # V block yields value -> print  
{ x > 0 ~ "pos" *~ "neg" } ? print()        # X block yields None -> print(None)  

{ x == 32 ~ True *~ False ?} -> val         # `val` is assigned a bool through a ternary  
{ risky() *? "fallback" ? } ? process()     # exception-safe value -> process  
```  

## Real world compression

Example function:  

! To be remade !  

## Operators(left-to-right precedence)  

1. () - function calls, grouping  
2. { ... } - blocks of execution, ignores semicolon frame delimiting  
3. \*$ \*? #? - compound operators  
4. ? ?= ~ \*~ - unary flow operators  
5. ; - statement boundary  

## Syntax by category

### Flow operator
Pipe previous value into next object  

```yp
Python: print("Hello, world!")
nohtyP: "Hello, world!" ? print()

Python: print("Hello"); input("nem > ")
nohtyP: "Hello" ? print(); "nem > " ? input()
```

Additionally pipes the result of a block out of the block  

```yp
; { *list: 1 5 ? range() ?} ? print() ;
```

Non-assignable/non-pipable objects cannot succeed flow operators, eg.:  

```yp
*: 0 5 1 ? range() ? ; nums
```

`nums` does NOT recieve the output of `range(0, 5, 1)` here.  
This is equivalent to the following python:  

```py
range(0, 5, 1)
nums
```

### Assignment  

```yp
Python: num:int = 80085
nohtyP: int: 80085 = num
```

The [walrus operator](https://www.w3schools.com/python/python_operators_assign.asp) `:=` is essentially equivalent to this paradigm, which is already suppported by nohtyP:  

```yp
3=x?print()
# x remains in block-frame namespace here.
```

This assumes that the type of the assigned variable returns itself in its `__new__` dunder.  
You may consider the following format too:  

```yp
{ text -> var1 ? } ? print()
```

However, this is assigning a variable inside a new block frame and flowing the result of the operation out,  
roughly attempting this in python:

```py
def _block(value: Any) -> Any:
    _t = type(value)
    return _t.__new__(_t, value)
print(_block("text"))
```

After the _block() function call completes, its local name binding `var1` is discarded.  
The returned value is consumed by the print() call and is never saved to a variable in the enclosing scope.

Additionally, any Python native augmented assignment is also applicable, such as:  

```py
num1, num2 = [0x12]*2
num2 |= 3
num1 *= 4
```

Native inline augmented assignments are statement-like: they update the target but emit `None` - or may not be implemented.  
Use an explicit operation followed by assignment when the resulting value is needed.  
Example below:

```yp
x += 1 ? print()    # prints None
x + 1 = x ? print() # prints the new x
```

Official implementation ought to adapt this form:

```py
def _block():
    nonlocal x
    try:
        x = x.__iadd__(1)
    except AttributeError: # CPython int doesnt have __iadd__ and falls back to __add__
        x = None
    return x
print(_block())

def _block():
    nonlocal x
    try:
        _t = type(1)
        x = x.__add__(_t.__new__(_t, 1))
    except AttributeError:
        x = None
    return x
print(_block())
```

Note that listed assignments are performed with the compund assignment below.  

### Composite literals

Assign a composite type (tuples, lists, sets, dictionaries) to the following object  
No brackets - type annotation defines container  
Dictionaries maintain key-value ordering partly due to type declaration compatibility.  

```yp
Python: ls:dict = {"type": "dict", "val": 8}
nohtyP: dict:"type":"dict","val":8 &? ls

nohtyP: list: string1 string2 &? one
nohtyP: dict[str, str|int]: value1:30 val2:hi &? two
```

As a complication, lists and tuples passed into functions like range() need to be unpacked:  

```py
range(*[1,2,1])
```

This is marked in the type declaration as such:  

```yp
*list: 1 2 1 ? range()
list: 2 45 3 &? var1 ; *: var1 ? range()
```

Notice that `?` is used for flowing the list as an argument, and not `&?`-assigning.  

Lest `range()` throws an exception. That's the price to pay for not passing arguments normally :)  
If it's declared to be unpacked, the translator will mark the passed object for unpacking at the next operation using the object.  
Else it's passed wholesale and *will* break.  

This 'unpacking mark' lasts ONLY until the next operation using the object takes place.  

On the upside, this forces type declaring in some capacity and is just good practice :3  

Additionally, assignment of container items to variables can be performed as such:  

```yp
*:(69,420) &? list:(item1,item2)
```

Which is equivalent to this kind of formatted assignment in Python:  

```py
items :tuple[tuple[int]|int] = ((6, 9), 420)
((item1, item2), item3) = items
```

### Namespace-scoped bareword resolution

You can define variables with normally impossible names.  
In CPython, this can be achieved by doing the following:

```py
namespace = {
    1: 3474397347,
}

exec("print( globals()[1] + globals()[1] )", namespace)
```

In nohtyP, the transpiler performs this abstraction automatically:

```yp
1:24,2:16&?ns1

§ns1{
    1+2?print()
}
```

This outputs `40`.  

`§` declares that the following block should execute within the specified namespace,  
similarly to passing a custom globals dictionary to `exec()`.
As namespace variables are stored as dictionary entries (See assignment below),  
their names can be any valid string, bareword, or numeral, not restricted to being Python identifiers.  

Quotation does not apply within namespace scopes; tokens are interpreted as namespace keys,  
rather than ordinary Python literals.  

Further examples of naming, in expanded format:  

```yp
'🔥': hello,
46: -1.48,
f"""exquisite\r""":False
#? namespace_two
```

### Control flow

WHILE (?= { }):  

```yp
Python: while(True): print("loop")
nohtyP: True ?= { 'loop' ? print() }
```

ITERATION (? ~ {}) (@ = current item):  

```yp
Python: for i in range(1, 20, 3): print(i)
nohtyP: *list: 1, 20, 3 ? range() ? ~ { @ ? print() }
```

CONDITIONALS (~ *~):  

```yp
Python: if True == 1: print("yes")
        else: print("no")
nohtyP: True == 1 ~ yes ? print() *~ no ? print()

Python: print( "yes" if True == 1 else "no" )
nohtyP: { True == 1 ~ yes *~ no ? } ? print()
```

COMPREHENSIONS (? ~ { ? }):  

```yp
Python: list = [x*2 for x in range(10) if x % 2]
nohtyP: 10 ? range() ? ~ { list: @ % 2 ~ @ * 2 ?} = list
```

Comprehensions depend on type declarations to be translated correctly into python.  
If none is given, falls back to generator comprehension. `(x*x for x in range(10))`  
Type should be declared at the very start of the comprehensions statement, as above.  

MATCH (? match { }):  

```yp
Python: test = "";
        match test:
            case "": ...
            case _: ...
nohtyP: "" = test; test ? match { "" ~ ... *~ _ ~ ... }

nohtyP: test ? match { 1, "s", *rest ~ ... }
# comparing tuple contents to `(1,s,Any*)`
```

### With/open  

Normal format in Python:

```py
with open("../file.txt", "a") as file:
    file.write(log_statement)

# Conceptually expands to:
file = open("../file.txt", "a")
manager = file
try:
    value = manager.__enter__()
    file = value
    file.append(log_statement)
except BaseException as e:
    if not manager.__exit__(type(e), e, e.__traceback__):
        raise
else:
    manager.__exit__(None, None, None)
```

The nohtyP form uses an unpack-marked dictionary entry with a modifier, similar to decorators on a block frame - as seen below.  

```yp
{
    log_statement ? file.write()
} <- *dict:
    file: *list: "../file.txt", "a" ? open(),
```

This also allows for simple stacking:  

```yp
{
    source.read() ? destination.write()
} <- *dict:
    source: *list: "input.txt", "r" ? open(),
    destination: *list: "output.txt", "w" ? open(),
```

is equivalent to:

```py
with open("input.txt", "r") as source, \
     open("output.txt", "w") as destination:
    destination.write(source.read())
```

Here the resulting `file` variable is immediately flowed into 

### Functions(reversed declaration)  

The function **body** appears first within a block, `{}`, followed by parameters (with optional defaults and type annotations), then the function name, optionally a return type, ending with `<- def`.  

```yp
Python:
def check(number1:int = 0) -> bool:
    return bool(number1)

nohtyP:
{ number1 ? bool() ? return } <- int: 0 = number1 <- check -> bool <- def
```

#### Rules for functions  

- `{ ... }` always encloses the full function body.  
- Parameters appear after `<-`  
- Default values appear before the parameter they belong to, piped with `?`.  
- The function name follows the parameter list after `<-`.  
- Return type annotations use `->` as in Python.  
- Function types follow `def` declaration (async, etc.)  
- Decorators follow last in line as `<- <decorator>`  
- You may omit parameters entirely for zero‑argument functions:  

```yp
{ "hello" ? print() } <- greet <- def <- @staticmethod
```

- The body is fully composable - any valid nohtyP statements work inside.  
- Within a function body, reversed definitions, assignments, and flow operators behave identically to top‑level code.  

Example:  

```yp
{ * : a b ? add() ? return } <- int : a int : b <- sum -> int <- def
```

Equivalent Python:  

```py
def sum(a: int, b: int) -> int:
    return add(a, b)
```

Lambda functions have the following equivalent syntax:  

```yp
Python: lambda x: *2
nohtyP: { @ * 2 } <- x <- lambda
```

Where once again, `@` holds the passed value.  

Async operates similarly, too:  

```yp
Python: async def func() {
            await something()
        }

nohtyP: {something() ? await} <- func <- def <- async
```

`async with` has not been decided how to handle.  
`async for` can be done as follows:  

```yp
async_iterable ? ~ { @ ? do_something() -> await } <- async
```

Assuming `async_iterable` supports `__aiter__` and `__anext__` dunders as well as `StopAsyncIteration` for async iteration.  
Its equivalent in python is something like this;  

```py
async for item in async_iterable:
    await do_something(item)

# Conceptually doing this:
iterator = async_iterable.__aiter__()
while True:
    try:
        item = await iterator.__anext__()
    except StopAsyncIteration:
        break
    await do_something(item)
```

`async with` is usually performed roughly as such:  

```py
async with AsyncResource() as resource:
    await resource.do_work()

# Full form is conceptually:
manager = AsyncResource()
resource = await manager.__aenter__()
try:
    await resource.do_work()
except BaseException as e:
    if not await manager.__aexit__(
        type(e),
        e,
        e.__traceback__
    ):
        raise
else:
    await manager.__aexit__(None, None, None)
```

This becomes itself in this form, as with regular `with`/`open()`.  

```yp
{
    resource.do_work()
} <- *dict:
    resource: AsyncResource(),
    <- async
```

#### Function calls and argument passage  

Calling a function with one positional and one keyword argument:  

```yp
Python: something(23, else=32)

nohtyP: 23 **dict: "else":32 ? something()
```

Here the dictionary is marked for KEYWORD unpacking - if it werent, itd be passed as a positional literal.  
This style is applicable in python, too, as:  

```py
something(23, **{'else':32})
#* resolves to
something(23, 'else'=32)
```

### Classes(reversed declaration)  

Classes use the same directional logic as functions.  
The class **body** appears first within a block, `{}`, followed by optional base classes or mixins, then the name, ending with `<- class`.  

```yp
Python:
class MyThing(Base1, Base2):
    def hi(self):
        print("hi")
        return

nohtyP:
{ { "hi" ? print() ; return } <- self ? hi <- def } <- Base1, Base2 -> MyThing <- class
```

#### Rules for classes  

- `{ ... }` always encloses the full class body (methods, attributes, inner definitions).  
- Base classes follow `<-` just like default arguments or type hints in function form.  
- You may omit base list:  

  ```yp
  { pass } <- MyPlain <- class
  ```

- The body is fully composable - any valid nohtyP statements work inside.  
- Within a class body, reversed function or attribute assignments behave identically to top‑level definitions.  
- Decorators follow last in line as `<- <decorator>`  

#### Example  

```yp
{ "init" ? print(); { name ? print() ? return } <- self, str:name ? greet <- def } <- Friendly <- class
```

Equivalent Python:  

```py
class Friendly:
    print("init")
    def greet(self, name: str):
        print(name)
        return
```

Dataclasses:  

```yp
int:x int:y ? Point <- class <- @dataclass
```

### Scope, Frames, and Error handling (* family)  

#### Scope and frame definition  

Normal Python scope is maintained for all but error handling.  

Error handling operations use a frame given by semicolon ; delimitation and blocks {}  
This frame is their scope both for handling errors and for implicit variable storage.  

There are two main kinds of frame used: semicolon and block.  
These depend on their level - that is, how far in, equivalent to indentation in regular python, do they appear?  
This level is measured in blocks, the second kind of frame

Semicolon frames are between semicolons on the same level, such as:  

```yp
smn() ; smn ? smn() ; { smn() ; cool ? print() ; *: 1 2 ? range() ? ass }
111111 2222222222222 3333333333333333333333333333333333333333333333333333
                       4444444 5555555555555555 666666666666666666666666
```

Here 1 through 6 are valid semicolon frames.  
1 through 3 are top-level, whilst 4 through 6 are inside a block and on the second level.  

Any error handling operations preformed in, say, 4,  
\- is unavailable to any other frame unless the result is written to a variable - where the Pythonic block scope is applicable.  

Block frames are given exclusively by block nesting:  

```yp
{ test() ; 23 ? range() ? ~ { @ / 2.7 ? } ? print() ; { 6 ? range() ? ~ { list: @ % 2 ~ @ * 2 ? } = stored } ; call() }
 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
                             22222222222               3333333333333333333333333333333333333333333333333333
                                                                         44444444444444444444444
```

Here 1 through 4 are all the valid block frames in the script.  
1 is top-level, 2 and 3 are second level, and 4 is third level.  

#### Operation - \*$name and \*?  

Store exception

```yp
nohtyP: unsafe() *$e
Python: try:
            unsafe()
        except Exception as e:
            _e = e
```

Handle w/o store

```yp
nohtyP: unsafe() *? "EXCEPTION" ? print()
Python: try:
            unsafe()
        except Exception:
            print("EXCEPTION")
```

Capture + continue + handle

```yp
nohtyP: unsafe() *$e ; safe() ; $e ? print()
Python: _e = Exception()
        try:
            unsafe()
        except Exception as e:
            _e = e
        safe()
        print(_e)
```

RULES:  

- *$name captures Exception objects into variable labeled $name  
- Exception actions only apply within the frame  
- Handlers can fail (not protected by self)  
- Variables persist (normal Python scope)  

#### Global error mode ( `set` )

```yp
nohtyP: *set -e ; risky() ; *set +e
```

Effect: All expressions auto-wrapped ( `try: expr except: $_setError = e` )  

*set +e clears $_setError  
*? still needs local exception to trigger, can read $_setError for diagnostics  

### Meta actions

```yp
Python: import subprocess
nohtyP: subprocess ? fetch

Python: from subprocess import run
nohtyP: subprocess : run ? fetch
```

## Optional intercompatibility with standard python

Standard Python syntax may appear interleaved with nohtyP syntax in .yp source; however, it is not required to be supported.  
Unrecognized constructs should be passed through unchanged to the Python compiler.  

```py  
import sys  
def normal_python(x): return x * 2  
class MyClass: pass  
x = [1, 2, 3]  
for i in x: print(i)  
try: risky() except: pass  
```  

My official implementation does not support Python, and i cannot be bothered to support passthrough for v1.  

## Compression examples

! TO BE REWRITTEN !

## Whitespace agnostic parsing example  

These should be both be valid and transpiled identically into the third block or equivalent.  

```yp
unsafe()*$e?safe()*?$e?print()
```

```yp
            unsafe()
        *$e
?
                                            safe()
    *?
$e
                ?
                    print()
```

```py
__value = None
_e:Exception = None
try:
    try:
        __value = unsafe()
    except Exception as e:
        _e = e
    safe(__value)
except Exception:
    print(_e)
```

## Runtime  

Pure Python 3.10+ superset. Transpiles to standard Python AST. No VM changes.  

The translator performs bareword resolution and whitespace normalization before AST translation.  
It preserves all standard Python semantics during mixed-syntax parsing.  
