# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""Recent uploads on the frontpage."""

from pathlib import Path
from types import SimpleNamespace

import pytest
from flask import Flask, render_template
from flask_babel import Babel

import invenio_override

TEMPLATES = Path(invenio_override.__file__).parent / "templates"


@pytest.fixture()
def app():
    """Flask application with the package templates and the links they need."""
    # The package templates without the package blueprint, the extension
    # adds routes to it and it can only be set up once.
    app = Flask("testapp", template_folder=str(TEMPLATES))
    Babel(app)
    app.add_url_rule("/search", "invenio_search_ui.search", lambda: "")
    app.add_template_filter(lambda value: value, "from_isodatetime")
    return app


def _record(description):
    return SimpleNamespace(
        created="2026-12-01T10:00:00",
        created_date_l10n_long="December 1, 2026",
        original=SimpleNamespace(
            view="/records/abcd-1234", schema_l10n="Research data"
        ),
        access_status=SimpleNamespace(id="open", icon="unlock", title_l10n="Open"),
        metadata=SimpleNamespace(
            titles=["Title"],
            creators=["Doe, Jane"],
            types=[],
            descriptions=[description],
        ),
    )


@pytest.mark.parametrize(
    "description",
    [
        # tags typed as text, stored escaped by the rich text editor
        "<p>&lt;img src=x onerror=alert(1)&gt;</p>",
        # entities without semicolon, decoded by striptags as well
        "&ltb&gtbold&lt/b&gt &lta href=https://example.org&gtlink&lt/a&gt",
    ],
)
def test_description_is_escaped(app, description):
    """Markup in a description shows as text, it never becomes a tag."""
    with app.test_request_context():
        html = render_template(
            "invenio_override/recent_uploads.html", records=[_record(description)]
        )
    assert "<img" not in html
    assert "<b>" not in html
    assert "<a href=https://example.org" not in html
    assert "&lt;" in html


def test_description_keeps_its_text(app):
    """Tags of the rich text go, entities show as the characters they stand for."""
    with app.test_request_context():
        html = render_template(
            "invenio_override/recent_uploads.html",
            records=[_record("<p>Wind &amp; weather in <em>Graz</em></p>")],
        )
    assert "Wind &amp; weather in Graz" in html
    assert "<em>" not in html
