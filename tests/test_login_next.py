# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""Where the login buttons send the user after signing in."""

import pytest
from flask import Flask
from flask_babel import Babel

from invenio_override import InvenioOverride
from invenio_override.login import login_next


@pytest.fixture()
def app():
    app = Flask("testapp")
    Babel(app)
    InvenioOverride(app)
    return app


def _next(app, query=""):
    with app.test_request_context("/login/" + query):
        return login_next()


def test_without_default_next_is_kept(app):
    assert _next(app, "?next=/records/abc") == "/records/abc"
    assert _next(app, "?next=/") == "/"
    assert _next(app) is None


@pytest.mark.parametrize("query", ["", "?next=", "?next=/"])
def test_default_replaces_missing_or_frontpage(app, query):
    app.config["OVERRIDE_LOGIN_DEFAULT_NEXT"] = "/me/overview"
    assert _next(app, query) == "/me/overview"


def test_default_keeps_a_real_page(app):
    app.config["OVERRIDE_LOGIN_DEFAULT_NEXT"] = "/me/overview"
    assert _next(app, "?next=/records/abc") == "/records/abc"


def test_template_gets_the_helper(app):
    with app.test_request_context("/login/?next=/x"):
        ctx = {}
        app.update_template_context(ctx)
        assert ctx["override_login_next"]() == "/x"
