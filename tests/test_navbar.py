# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""The navbar: Dashboard menu and help modal."""

from pathlib import Path
from types import SimpleNamespace

import pytest
from flask import Flask, render_template
from flask_babel import Babel
from flask_menu import Menu
from jinja2 import ChoiceLoader, DictLoader, FileSystemLoader

import invenio_override
from invenio_override import InvenioOverride

TEMPLATES = Path(invenio_override.__file__).parent / "templates"


@pytest.fixture()
def app():
    """Flask application that renders navbar.html with stand-ins for its globals."""
    app = Flask("testapp")
    Babel(app)
    Menu(app)
    InvenioOverride(app)
    app.jinja_loader = ChoiceLoader(
        [FileSystemLoader(str(TEMPLATES)), DictLoader({"login.html": ""})]
    )
    app.config.update(
        THEME_HEADER_LOGIN_TEMPLATE="login.html",
        OVERRIDE_SHOW_RDM_SEARCH=True,
        OVERRIDE_SHOW_CONTACT=True,
    )
    app.jinja_env.globals.update(
        url_for_security=lambda endpoint, **kwargs: "/login/",
        current_i18n=SimpleNamespace(get_locales=lambda: [], language="en"),
    )
    return app


def _render(app, entries, authenticated=True):
    with app.test_request_context():
        return render_template(
            "invenio_override/navbar.html",
            current_user=SimpleNamespace(is_authenticated=authenticated),
            override_dashboard_entries=entries,
            override_header_links=[],
        )


def _dashboard(html):
    start = html.index('href="/me/overview"')
    return html[start : html.index("header-topbar-dropdown", start + 1)]


ENTRY = {"key": "a", "title": "Archive", "url": "/archive", "divider_before": True}


def test_dashboard_menu_lists_the_entries(app):
    """The menu shows the visible entries, with their divider."""
    html = _render(app, [ENTRY])
    assert 'href="/archive"' in html
    assert "header-topbar-dropdown-divider" in html
    assert "topbar-arrow" in _dashboard(html)


def test_dashboard_menu_without_entries(app):
    """Nothing visible: the link stays, the empty menu and its arrow go."""
    html = _render(app, [])
    assert 'href="/me/overview"' in html
    assert "topbar-arrow" not in _dashboard(html)
    assert "Log in for more features" not in html


def test_dashboard_menu_anonymous(app):
    """Anonymous visitors get the login item."""
    html = _render(app, [], authenticated=False)
    assert "Log in for more features" in html
    assert "topbar-arrow" in _dashboard(html)


def test_help_modal_upload_limit(app):
    """The help modal shows OVERRIDE_CONTACT_UPLOAD_LIMIT_TEXT."""
    assert "default policy of 10GB." in _render(app, [ENTRY])
    app.config["OVERRIDE_CONTACT_UPLOAD_LIMIT_TEXT"] = "Ask us for more than 50 GB"
    html = _render(app, [ENTRY])
    assert "Ask us for more than 50 GB" in html
    assert "10GB" not in html
