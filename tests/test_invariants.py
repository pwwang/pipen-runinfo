from pipen_runinfo.session_info import _leading_is_inert, inject_session_code_python


def test_leading_is_inert_examples():
    assert _leading_is_inert("")
    assert _leading_is_inert("  \n\t\n")
    assert _leading_is_inert("# comment\n")
    assert _leading_is_inert('"""doc"""\n')
    assert not _leading_is_inert("x = 1\n")
    assert not _leading_is_inert('"""doc"""\nx = 1\n')
    assert not _leading_is_inert("import os\nfrom __future__ import annotations\n")


def test_inject_python_ordering():
    script = '"""Doc."""\nfrom __future__ import annotations\nimport os\n'
    out = inject_session_code_python(script, True, False)
    i_doc = out.index('"""Doc."""')
    i_future = out.index("from __future__ import annotations")
    i_inject = out.index("# Inserted by pipen_runinfo")
    i_orig = out.index("import os")
    assert i_doc < i_future < i_inject < i_orig
    assert out.count("from __future__ import annotations") == 1


def test_inject_python_future_once():
    script = 'from __future__ import annotations\nx = 1\n'
    out = inject_session_code_python(script, False, True)
    assert out.count("from __future__ import annotations") == 1
    assert out.index("from __future__ import annotations") < out.index("Inserted by pipen_runinfo") < out.index("x = 1")

    # future import inside a string is not treated as a real statement
    script2 = 'x = """\nfrom __future__ import annotations\n"""\n'
    out2 = inject_session_code_python(script2, True, False)
    assert out2.index("Inserted by pipen_runinfo") < out2.index('x = """')
