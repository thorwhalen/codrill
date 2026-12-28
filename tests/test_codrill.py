"""Basic tests for codrill."""

from codrill import snippets_of_funcs, callables_of_module, Exercises


def _sample_func(x, y):
    """Add two numbers together."""
    return x + y


def _another_func(items):
    """Return the first item of a list."""
    return items[0]


import types

_test_module = types.ModuleType('_test_module')
_test_module.__name__ = '_test_module'
_test_module._sample_func = _sample_func
_test_module._sample_func.__module__ = '_test_module'
_test_module._another_func = _another_func
_test_module._another_func.__module__ = '_test_module'


def test_callables_of_module():
    callables = list(callables_of_module(_test_module))
    names = {f.__name__ for f in callables}
    assert '_sample_func' in names
    assert '_another_func' in names


def test_snippets_of_funcs_with_list():
    funcs = [_sample_func, _another_func]
    snippets = list(snippets_of_funcs(funcs))
    assert len(snippets) == 2
    assert 'Add two numbers together' in snippets[0]


def test_snippets_of_funcs_with_module():
    snippets = list(snippets_of_funcs(_test_module))
    assert len(snippets) >= 2


def test_exercises_class():
    funcs = [_sample_func, _another_func]
    e = Exercises(funcs)
    assert len(e.snippets) == 2


def test_print_random_exercise_prints_every_exercise_and_no_other(capsys):
    e = Exercises([_sample_func, _another_func])
    for _ in range(200):
        e.print_random_exercise()
    printed = capsys.readouterr().out
    assert sum(printed.count(snippet) for snippet in e.snippets) == 200
    assert all(snippet in printed for snippet in e.snippets)


def _long_func(x):
    """Add one, four times."""
    x += 1
    x += 1
    x += 1
    x += 1
    return x


def test_functions_with_too_many_code_lines_are_left_out():
    # The definition, four additions and the return: the doc line does not count.
    assert len(list(snippets_of_funcs([_long_func], max_code_lines=6))) == 1
    assert list(snippets_of_funcs([_long_func], max_code_lines=5)) == []


def test_docstring_layout_does_not_change_the_code_limit():
    def multiline(x, y):
        """
        Add two numbers together.
        """
        return x + y

    funcs = [_sample_func, multiline]
    snippets = list(snippets_of_funcs(funcs, max_code_lines=2, max_doc_lines=1))
    assert len(snippets) == 2
    assert snippets[1] == "multiline(x, y)\n'''Add two numbers together.'''"
    assert list(snippets_of_funcs(funcs, max_code_lines=1)) == []


def test_escaped_newline_counts_as_two_doc_lines_but_one_source_line():
    def escaped(x):
        """First line.\nSecond line."""
        return x

    assert list(snippets_of_funcs([escaped], max_code_lines=1)) == []
    assert list(snippets_of_funcs([escaped], max_doc_lines=1)) == []
    assert len(list(snippets_of_funcs([escaped], max_code_lines=2, max_doc_lines=2))) == 1


def _with_doc(func, doc="Add one."):
    func.__doc__ = doc
    return func


# fmt: off
_lambda_on_its_own_line = _with_doc(
    lambda x: x + 1)  # with the bracket, this line alone does not parse
# fmt: on


def test_source_lines_that_do_not_parse_alone_do_not_stop_the_listing():
    snippets = list(snippets_of_funcs([_lambda_on_its_own_line, _sample_func]))
    assert len(snippets) == 2
    assert "Add one." in snippets[0]


def test_an_invalid_escape_in_a_docstring_gives_no_warning(recwarn, tmp_path):
    path = tmp_path / "escaped.py"
    path.write_text('def f(x):\n    "Match \\d."\n    return x\n')
    namespace = {}
    exec(compile(path.read_text(), str(path), "exec"), namespace)
    recwarn.clear()
    assert len(list(snippets_of_funcs([namespace["f"]]))) == 1
    assert not recwarn.list
