"""Tests for report validation and HTML escaping."""

import json

import pytest

from main import load_report, render_html


def test_report_data_is_rendered_with_escaping():
    """User-provided text is escaped in the template output."""
    html = render_html({"title": "<script>", "sections": []})
    assert "<script>" not in html
    assert "&lt;script&gt;" in html


def test_invalid_report_shape_is_rejected(tmp_path):
    """Malformed report sections fail with an actionable error."""
    path = tmp_path / "bad.json"
    path.write_text(json.dumps({"title": "Bad", "sections": ["no"]}), encoding="utf-8")
    with pytest.raises(ValueError, match="Each section"):
        load_report(path)
