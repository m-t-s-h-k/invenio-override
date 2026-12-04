# SPDX-FileCopyrightText: 2026 Graz University of Technology.
# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""Visibility tests."""

from types import SimpleNamespace

import pytest
from flask import Flask, g
from flask_menu import Menu, current_menu

from invenio_override import InvenioOverride
from invenio_override.visibility import (
    current_roles,
    is_visible,
    menu_entry_visible,
    menu_rule,
    public_entries,
    visible_entries,
)


@pytest.fixture()
def app():
    """Flask application without i18n, the visibility checks dont need it."""
    app = Flask("testapp")
    InvenioOverride(app)
    return app


def _identity(*roles):
    return SimpleNamespace(
        provides=[SimpleNamespace(method="role", value=role) for role in roles]
    )


def test_is_visible_without_restrictions(app):
    """An entry without roles and rule is visible to everyone."""
    with app.test_request_context():
        assert is_visible({"text": "Link", "url": "/link"})


def test_is_visible_by_role(app):
    """An entry with roles needs one of them."""
    entry = {"text": "Link", "url": "/link", "roles": ["archive-manager"]}
    with app.test_request_context():
        g.identity = _identity("archive-manager")
        assert is_visible(entry)
    with app.test_request_context():
        g.identity = _identity("other-role")
        assert not is_visible(entry)


def test_is_visible_by_rule(app):
    """An entry with a rule follows the rule."""
    app.config["OVERRIDE_VISIBILITY_RULES"] = {
        "on": lambda: True,
        "off": lambda: False,
    }
    with app.test_request_context():
        assert is_visible({"url": "/a", "visible": "on"})
        assert not is_visible({"url": "/a", "visible": "off"})


def test_is_visible_unknown_rule_fails_closed(app):
    """An unknown rule name keeps the entry hidden."""
    with app.test_request_context():
        assert not is_visible({"url": "/a", "visible": "unknown"})


def test_visible_entries_filters(app):
    """Only the visible entries remain."""
    app.config["OVERRIDE_VISIBILITY_RULES"] = {"off": lambda: False}
    entries = [
        {"text": "Everyone", "url": "/a"},
        {"text": "Hidden", "url": "/b", "visible": "off"},
    ]
    with app.test_request_context():
        assert [e["text"] for e in visible_entries(entries)] == ["Everyone"]


def test_public_entries_strips_visibility_keys(app):
    """The client never sees roles or rule names."""
    entries = [{"text": "Link", "url": "/a", "roles": ["x"], "visible": "r"}]
    app.config["OVERRIDE_VISIBILITY_RULES"] = {"r": lambda: True}
    with app.test_request_context():
        g.identity = _identity("x")
        assert public_entries(entries) == [{"text": "Link", "url": "/a"}]


def test_communities_menu_is_shown_by_default(app):
    """Existing instances keep the Communities menu without a config change."""
    assert app.config["OVERRIDE_SHOW_COMMUNITIES_MENU"] is True


@pytest.fixture()
def menu_app():
    """Flask application with Flask-Menu and two registered entries."""
    app = Flask("testapp")
    Menu(app)
    InvenioOverride(app)
    with app.app_context():
        current_menu.submenu("main.archive").register(
            text="Archive",
            external_url="/archive",
            visible_when=lambda: "archive" in current_roles(),
        )
        current_menu.submenu("plus.deposit").register(
            text="New upload", external_url="/uploads/new"
        )
    app.config["OVERRIDE_VISIBILITY_RULES"] = {
        "can_archive": menu_rule("main.archive"),
        "can_deposit": menu_rule("plus.deposit"),
        "unregistered": menu_rule("main.nobody"),
    }
    return app


def test_menu_rule_follows_visible_when(menu_app):
    """A menu rule passes where the menu entry shows."""
    with menu_app.test_request_context():
        g.identity = _identity("archive")
        assert is_visible({"url": "/archive", "visible": "can_archive"})
        assert is_visible({"url": "/uploads/new", "visible": "can_deposit"})
    with menu_app.test_request_context():
        g.identity = _identity("student")
        assert not is_visible({"url": "/archive", "visible": "can_archive"})
        assert is_visible({"url": "/uploads/new", "visible": "can_deposit"})


def test_menu_rule_fails_closed(menu_app, app):
    """An unregistered entry and an app without Flask-Menu hide the entry."""
    with menu_app.test_request_context():
        g.identity = _identity("archive")
        assert not is_visible({"url": "/x", "visible": "unregistered"})
        # asking did not create the entry
        assert current_menu.submenu("main.nobody", auto_create=False) is None
    with app.test_request_context():
        assert not menu_entry_visible("main.archive")
