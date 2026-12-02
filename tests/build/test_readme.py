# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generated README metadata must not expose the checkout location."""

from pathlib import Path

from nutrimatic.build.readme import _write_front_matter


def test_checkout_independent_readme(tmp_path: Path) -> None:
    """Identical sources at different absolute paths produce identical content."""
    results = []
    for name in ("checkout-one", "checkout-two"):
        root = tmp_path / name
        source = root / "docs/jekyll/README.md"
        source.parent.mkdir(parents=True)
        source.write_text("# Example\n", encoding="utf-8")
        temporary = root / "temporary.md"
        _write_front_matter(temporary, source, root / "README.md")
        text = temporary.read_text(encoding="utf-8")
        assert "Edit docs/jekyll/README.md instead." in text
        assert str(root) not in text
        results.append(text)
    assert results[0] == results[1]


def test_external_source_has_generic_metadata(tmp_path: Path) -> None:
    """External source paths never appear in the output comment."""
    source = tmp_path / "external" / "README.md"
    source.parent.mkdir()
    source.write_text("# Example\n", encoding="utf-8")
    temporary = tmp_path / "temporary.md"
    _write_front_matter(temporary, source, tmp_path / "output/README.md")
    assert "Edit the source README.md instead." in temporary.read_text()
    assert str(source) not in temporary.read_text()


def test_comment_delimiter_has_generic_metadata(tmp_path: Path) -> None:
    """A source path cannot terminate the generated HTML comment."""
    source = tmp_path / "docs--example" / "README.md"
    source.parent.mkdir()
    source.write_text("# Example\n", encoding="utf-8")
    temporary = tmp_path / "temporary.md"
    _write_front_matter(temporary, source, tmp_path / "README.md")
    assert "Edit the source README.md instead." in temporary.read_text()
    assert "docs--example" not in temporary.read_text()
