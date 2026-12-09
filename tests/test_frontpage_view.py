# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""The frontpage view without invenio-global-search."""

from flask import Flask

from invenio_override import views


def test_no_search_without_global_search(monkeypatch):
    """Without global search the view neither searches nor serializes."""

    def fail(*args, **kwargs):
        raise AssertionError("the frontpage must not search records")

    rendered = {}

    def render(template, **context):
        rendered.update(context, template=template)
        return "ok"

    monkeypatch.setattr(views, "GLOBAL_SEARCH", False)
    monkeypatch.setattr(views, "FrontpageRecordsSearch", fail)
    monkeypatch.setattr(views, "records_serializer", fail)
    monkeypatch.setattr(views, "render_template", render)

    with Flask("testapp").test_request_context("/"):
        assert views.index() == "ok"

    assert rendered["records"] == []
    assert rendered["global_search"] is False
    assert rendered["template"] == "invenio_override/frontpage.html"
