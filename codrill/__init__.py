"""
Extract code exercises from code itself

Example uses:

```python
from codrill import snippets_of_funcs
import ut.util.uiter as m  # find here: https://github.com/thorwhalen/ut/blob/master/util/uiter.py

for snippet in snippets_of_funcs(m, max_code_lines=4, max_doc_lines=30):
    if not snippet.startswith('_'):
        print(snippet)
        print()
```

To get random exercises:

```python
from codrill import Exercises
import more_itertools.more as m
e = Exercises(m)

# and then repeatedly ask for random exercises.
e.print_random_exercise()
```

This `Exercises` class is meant to be subclassed to include tracking of exercises presented,
and possibly performance metrics (explicitly self-declared or inferred from a response).
These statistics can then be used to chose the exercises not randomly, but so as to
optimize learning.

"""

import ast
import warnings
from inspect import getsourcelines, getdoc, ismodule, signature
from random import choice


def callables_of_module(m):
    for func in filter(
        lambda func: getattr(func, "__module__", None) == m.__name__,
        filter(callable, map(lambda a: getattr(m, a), dir(m))),
    ):
        yield func


def _docstring_source_lines(source_lines):
    source = "".join(source_lines)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")  # e.g. an invalid escape in a docstring
            if source[0].isspace():
                # Keep the indentation of nested definitions and multiline strings.
                definition = ast.parse("if True:\n" + source).body[0].body[0]
            else:
                definition = ast.parse(source).body[0]
    except SyntaxError:  # the lines of a lambda can be a part of a statement
        return 0
    if not isinstance(
        definition, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    ):
        return 0
    if ast.get_docstring(definition, clean=False) is None:
        return 0
    docstring = definition.body[0]
    return docstring.end_lineno - docstring.lineno + 1


def snippets_of_funcs(
    funcs, max_code_lines=12, max_doc_lines=15, ignored_exceptions=(ValueError,)
):
    if ismodule(funcs):
        funcs = callables_of_module(funcs)

    for func in funcs:
        doc = getdoc(func)
        if doc:
            try:
                if len(doc.split("\n")) > max_doc_lines:
                    continue
                source_lines, _ = getsourcelines(func)
                code_lines = len(source_lines) - _docstring_source_lines(source_lines)
                if code_lines <= max_code_lines:
                    yield f"{func.__name__}{signature(func)}\n'''{doc}'''"
            except ignored_exceptions:
                pass


class Exercises:
    def __init__(
        self,
        funcs,
        max_code_lines=12,
        max_doc_lines=15,
        ignored_exceptions=(ValueError,),
    ):
        _gen = snippets_of_funcs(
            funcs, max_code_lines, max_doc_lines, ignored_exceptions
        )
        self.snippets = list(_gen)

    def print_random_exercise(self):
        print(choice(self.snippets))
