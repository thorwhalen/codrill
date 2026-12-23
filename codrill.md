> built 2026-12-23 20:23 UTC from a9a62bf (main) · codrill 0.0.3. Details: build_info.json

# index.html.md

# codrill

Extract code exercises from code itself

To install:	`pip install codrill`

There’s so many extremely useful gems in builtins (there’s also a lot of useless noise).
Personally, I use `collections`, `itertools` and `functools` as well as `map` and `zip` constantly.
Also recently, `contextlib`.

Sometimes, you can avoid a many line function simply by putting a few right builtin elements together.

Knowing what’s out there is a first step.

But it’s not enough. You got to think of these components when a problem arises.
So you need actual practice.

For example, what would the one liner be to implement this function:

```python
def nth(iterable, n, default=None):
    "Returns the nth item or a default value"
    return ...  # fill in the blanks
```

See the answer in [itertools recipes](https://docs.python.org/3/library/itertools.html#itertools-recipes).
The latter contains many more opportunities for such exercises.

But it would be nice to be able to extract these automatically from code. So here’s my little version of that.

# Examples:

## `more_itertools`

To get random exercises for the `more_itertools` module
(need to pip install it if you don’t have it).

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

## itertools recipes

I don’t know of a pip installable package for the
[itertools recipes](https://docs.python.org/3/library/itertools.html#itertools-recipes)
so I copied that code and put in a local file under `.../ut/util/uiter.py`.

Using that setup, in the following I’ll print out all the exercises that
have no more than 30 lines of docs and 4 lines of code.
This filtering helps to not get exercises that are too large in their
description (the docs) or their solution (the code).

```python
from codrill import snippets_of_funcs
import ut.util.uiter as m
# find the file for uiter here:
#   https://github.com/thorwhalen/ut/blob/master/util/uiter.py

for snippet in snippets_of_funcs(m, max_code_lines=4, max_doc_lines=30):
    if not snippet.startswith("_"):
        print(snippet)
        print()
```


# api.html.md

# API reference

| [`codrill`](_autosummary/codrill.html.md#module-codrill)   | Extract code exercises from code itself   |
|---------------------------------------------------------------------------|-------------------------------------------|


# _autosummary/codrill.html.md

# codrill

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

### Functions

| `callables_of_module`(m)                          |    |
|---------------------------------------------------|----|
| `snippets_of_funcs`(funcs[, max_code_lines, ...]) |    |

### Classes

| `Exercises`(funcs[, max_code_lines, ...])   |    |
|---------------------------------------------|----|


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-23 20:23 UTC** from commit a9a62bf on branch main, for **codrill 0.0.3** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a9a62bf835ad89c10d62c13c901c30508798bd2f |
| Branch              | main                                     |
| Tags at this commit | 0.0.3                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/codrill    |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/codrill                                                            |
| Run          | 51429607919                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 38a08c9dfc4f2f046fa9f024e1dd37dea619370f (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #006c72                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.3, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/codrill && cd codrill
git checkout a9a62bf835ad89c10d62c13c901c30508798bd2f
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


