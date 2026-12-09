# SPDX-FileCopyrightText: 2020-2026 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""invenio module for configurable theme."""

import secrets
import traceback
from functools import wraps

from flask import Blueprint, current_app, g, redirect, render_template, url_for
from flask_login import current_user, login_required
from invenio_communities.proxies import current_communities
from invenio_rdm_records.proxies import current_rdm_records
from invenio_rdm_records.resources.serializers import UIJSONSerializer

try:
    from invenio_records_global_search.resources.serializers import (
        GlobalSearchJSONSerializer,
    )

    GLOBAL_SEARCH = True
except ImportError:
    GLOBAL_SEARCH = False
from invenio_search.engine import dsl
from invenio_users_resources.proxies import current_user_resources

from .search import FrontpageRecordsSearch

blueprint = Blueprint(
    "invenio-override",
    __name__,
    template_folder="templates",
    static_folder="static",
)


@blueprint.route("/me/overview")
@login_required
def overview():
    """Render the user overview dashboard."""
    url = current_user_resources.users_service.links_item_tpl.expand(
        g.identity, current_user
    )["avatar"]
    is_authenticated = current_identity_is_authenticated()

    return render_template(
        "invenio_override/overview.html",
        is_authenticated=is_authenticated,
        user_avatar=url,
    )


def records_serializer(records=None) -> list:
    """
    Serialize a list of records.

    :param records: List of records to serialize.
    :returns: Serialized records as a list of dictionaries.
    """
    if GLOBAL_SEARCH:
        serializer = GlobalSearchJSONSerializer()
    else:
        serializer = UIJSONSerializer()

    return [serializer.dump_obj(r.to_dict()) for r in records]


def index():
    """
    Render the frontpage.

    With invenio-global-search the frontpage lists the most recent records
    itself (``recent_uploads.html``). Without it the InvenioRDM list renders
    them in the browser through the records API, so nothing is searched
    here: the search below checks no permissions and also returns deleted
    records, whose tombstone dates the UI serializer cannot format (a
    deleted record among the newest three made the frontpage fail).
    """
    records = []
    if GLOBAL_SEARCH:
        hits = FrontpageRecordsSearch()[:3].sort("-created").execute()
        records = records_serializer(hits)

    return render_template(
        "invenio_override/frontpage.html",
        records=records,
        global_search=GLOBAL_SEARCH,
    )


def default_error_handler(e: Exception) -> tuple:
    """Handle unhandled errors.

    Generates a unique error ID, logs the full traceback with it, and renders
    the error page. The error ID makes it easy to correlate a user-reported
    error with the corresponding log entry.

    :param e: Exception raised.
    :returns: Rendered error page with HTTP 500 status.
    """
    error_id = secrets.token_hex(4)
    tb = "".join(traceback.format_exception(e))
    current_app.logger.error(
        "(caught by invenio-override default_error_handler):\n"
        "Error ID: #%s\nException class: %s\nException: %s\n%s",
        error_id,
        type(e),
        e,
        tb,
    )
    return (
        render_template(current_app.config["THEME_500_TEMPLATE"], error_id=error_id),
        500,
    )


@blueprint.app_template_filter("make_dict_like")
def make_dict_like(value: str, key: str) -> dict[str, str]:
    """
    Convert a value to a dict-like structure.

    :param value: The value to include in the dictionary.
    :param key: The key associated with the value.
    :returns: A dictionary with the given key-value pair.
    """
    return {key: value}


@blueprint.app_template_filter("cast_to_dict")
def cast_to_dict(attr_dict: dsl.AttrDict) -> dict:
    """
    Convert an AttrDict to a regular dictionary.

    :param attr_dict: The AttrDict to convert.
    :returns: The converted dictionary.
    """
    return dsl.AttrDict.to_dict(attr_dict)


def comingsoon() -> str:
    """
    Render the coming soon page.

    :returns: Rendered HTML for the coming soon page.
    """
    return render_template("invenio_override/comingsoon.html")


def make_redirect(target: str, endpoint: str = "redirect"):
    """Return a view function that redirects to target."""

    def view():
        return redirect(target)

    view.__name__ = endpoint
    return view


def locked(e) -> str:
    """
    Render the locked error page.

    :param e: Exception raised for a locked resource.
    :returns: Rendered HTML for the locked error page.
    """
    return render_template("invenio_override/423.html")


@blueprint.route("/help")
def help_page():
    """Render the help page."""
    return render_template("invenio_override/help.html")


@blueprint.route("/communities")
def communities_frontpage():
    """Render the communities overview page."""
    can_create = current_communities.service.check_permission(g.identity, "create")
    return render_template(
        "invenio_override/communities_frontpage.html",
        permissions=dict(can_create=can_create),
    )


@blueprint.route("/records/search")
def records_search():
    """
    Render the search page UI.

    Adds a new endpoint at repository.tugraz.at/records/search,
    serving as the dedicated search page for RDM records.
    """
    return render_template("invenio_override/search.html")


def current_identity_is_authenticated() -> bool:
    """Check whether the current identity is authenticated via remote auth."""
    rdm_service = current_rdm_records.records_service
    return rdm_service.check_permission(
        g.identity, current_app.config["OVERRIDE_AUTHENTICATED_ROLE"]
    )


def require_authenticated(view_func):
    """Decorator to guard views against unauthenticated users."""

    @wraps(view_func)
    def decorated_view(*args, **kwargs):
        if not current_identity_is_authenticated():
            return redirect(url_for("invenio-override.overview"))
        return view_func(*args, **kwargs)

    return decorated_view
