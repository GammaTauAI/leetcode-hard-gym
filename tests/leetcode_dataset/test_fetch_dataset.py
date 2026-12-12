from bs4 import BeautifulSoup

from leetcode_dataset.lib.fetch_dataset import html_to_markdown


def _convert(html: str) -> str:
    return html_to_markdown(BeautifulSoup(html, features="html.parser"))


def test_superscript_is_kept_in_constraints():
    # 10<sup>5</sup> must not collapse into 105.
    converted = _convert("<code>0 &lt;= grid[i][j] &lt;= 10<sup>5</sup></code>")

    assert "10^5" in converted
    assert "105" not in converted


def test_subscript_is_kept_in_constraints():
    converted = _convert(
        "<p>Constraints:</p><ul><li><code>a<sub>i</sub> &lt;= 10<sup>9</sup></code></li></ul>"
    )

    assert "a_i" in converted
    assert "10^9" in converted


def test_superscript_outside_code_is_kept():
    converted = _convert("<p>Return x<sup>2</sup> where x is the value.</p>")

    assert "x^2" in converted


def test_description_without_sup_or_sub_is_unchanged():
    converted = _convert("<p>Given an array <code>nums</code>, return the sum.</p>")

    assert converted == "Given an array `nums`, return the sum."
