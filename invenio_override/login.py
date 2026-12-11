# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""Where the login buttons send the user after signing in."""

from flask import current_app, request


def login_next():
    """The ``next`` the login buttons pass on, or None.

    The login page's ``next``; ``OVERRIDE_LOGIN_DEFAULT_NEXT`` instead when
    there is none or it is the frontpage. Each login view still checks that
    the target is local before redirecting.

    Without a ``next`` the eduGAIN request falls back to the HTTP referrer,
    which is the institution page itself, so a successful eduGAIN login
    ended on "Find your institution" again.
    """
    target = request.args.get("next") or ""
    default = current_app.config.get("OVERRIDE_LOGIN_DEFAULT_NEXT")
    if default and target in ("", "/"):
        return default
    return target or None
