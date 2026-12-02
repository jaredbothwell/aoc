from aoc.examples import extract_first_example

PAGE = """
<article><p>For example:</p>
<pre><code>1 &lt; 2
<em>3</em> &amp; 4
</code></pre>
<pre><code>second</code></pre></article>
"""


def test_extracts_first_example_without_markup():
    assert extract_first_example(PAGE) == "1 < 2\n3 & 4"


def test_returns_none_without_example():
    assert extract_first_example("<article><p>nothing</p></article>") is None
