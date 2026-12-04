# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""The help box ("We can help with:")."""

from pathlib import Path

import pytest
from flask import Flask, render_template
from flask_babel import Babel

import invenio_override
from invenio_override import InvenioOverride

TEMPLATES = Path(invenio_override.__file__).parent / "templates"


@pytest.fixture()
def app():
    """Flask application with the package config and templates."""
    app = Flask("testapp", template_folder=str(TEMPLATES))
    Babel(app)
    InvenioOverride(app)
    return app


def _render(app):
    with app.test_request_context():
        return render_template("invenio_override/contact_us.html")


def test_upload_limit_default(app):
    """Without config the box keeps the text it always had."""
    assert "default policy of 10GB." in _render(app)


def test_upload_limit_own_text(app):
    """An instance names its own limit."""
    app.config["OVERRIDE_CONTACT_UPLOAD_LIMIT_TEXT"] = "Uploads above 50 GB & more"
    html = _render(app)
    assert "Uploads above 50 GB &amp; more" in html
    assert "10GB" not in html


def test_upload_limit_empty_drops_the_item(app):
    """An empty text drops the item, the other items stay."""
    app.config["OVERRIDE_CONTACT_UPLOAD_LIMIT_TEXT"] = ""
    html = _render(app)
    assert "10GB" not in html
    assert html.count("<li>") == 3


def test_navbar_reads_the_same_text(app):
    """The help modal of the navbar uses the variable as well."""
    source = (TEMPLATES / "invenio_override" / "navbar.html").read_text()
    app.jinja_env.parse(source)
    assert "config.OVERRIDE_CONTACT_UPLOAD_LIMIT_TEXT" in source
    assert "10GB" not in source
