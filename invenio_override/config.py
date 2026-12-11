# SPDX-FileCopyrightText: 2020-2026 Graz University of Technology.
# SPDX-FileCopyrightText: 2026 University of Graz.
# SPDX-License-Identifier: MIT

"""invenio module for configurable theme."""

from collections.abc import Callable

from invenio_i18n import lazy_gettext as _

from .dashboard import DashboardEntry
from .visibility import (
    can_upload_oer,
    can_upload_publications,
    is_curator,
    show_publications,
)

# ============================================================================
# Search Configuration
# ============================================================================
OVERRIDE_SHOW_PUBLICATIONS_SEARCH = False
"""Enable or disable the publication search feature."""

OVERRIDE_SHOW_EDUCATIONAL_RESOURCES = False
"""Enable or disable the educational resources search feature."""

OVERRIDE_SHOW_RDM_SEARCH = False
"""Force UI to show only Research Results (RDM) in search/overview components."""

# ============================================================================
# Right Section Configuration
# ============================================================================
OVERRIDE_RIGHT_SECTION_TITLE = True
"""Title for the right section."""

OVERRIDE_SHOW_RIGHT_CONTACT_EMAIL = True
"""Contact Email for the right section."""

OVERRIDE_RIGHT_SECTION_CONTACT_EMAIL = "support@example.com"
"""Contact email displayed in the right section."""

OVERRIDE_CONTACT_UPLOAD_LIMIT_TEXT = _(
    "Increase upload limit beyond our default policy of 10GB."
)
"""The upload limit item of "We can help with:" in the help box.

An instance with another limit sets its own text; an empty value drops
the item."""

# ============================================================================
# Frontpage and Resource Overview
# ============================================================================
OVERRIDE_FRONTPAGE_RIGHT = True
"""Frontpage right section"""

OVERRIDE_FRONTPAGE_SUBTITLE = ""
"""Subtitle displayed below the frontpage title in the hero section."""

OVERRIDE_FRONTPAGE_SEARCH_PLACEHOLDER = _(
    "Use this dropdown to search across different resource types"
)
"""Placeholder of the frontpage search field."""

OVERRIDE_FRONTPAGE_SHOW_NEW_COMMUNITIES = True
"""Show the "New communities" tab next to "Recent uploads" on the frontpage."""

OVERRIDE_SHOW_COMMUNITIES_MENU = True
"""Show the "Communities" menu in the navbar.

False hides the menu, for instances that do not use communities (together
with ``OVERRIDE_FRONTPAGE_SHOW_NEW_COMMUNITIES = False``). The communities
pages stay reachable by URL; this only changes the navigation."""

OVERRIDE_REASONS_PARTNER = "CERN"
"""Trusted partner name shown in the 'Why use X?' reasons strip on the frontpage."""

OVERRIDE_REASONS_BG = None
"""CSS background for the 'Why use X?' reasons strip (e.g. 'linear-gradient(120deg, #5e5e5e 0%, #727272 100%)'). None = use Less variable @footerBottomBackground."""

OVERRIDE_LOGIN_DEFAULT_NEXT = None
"""Where the login buttons send the user after signing in when the login page
has no ``next``, or only ``next=/`` (the frontpage's "Log in" link), e.g.
"/me/overview". None = keep ``next`` as it is."""

OVERRIDE_LOGIN_OAUTH_PROVIDERS = None
"""OAuth provider keys to show on the login page (e.g. ['keycloak_mug']).
None = show all providers configured in OAUTHCLIENT_REMOTE_APPS."""

OVERRIDE_HEADER_LOGO_LEFT = None
"""Path to a secondary logo shown on the left side of the navbar (e.g. 'images/library_logo.png').
None = no secondary logo displayed."""

OVERRIDE_HEADER_TEXT_LINE1 = None
"""First line of institution text shown in the navbar next to the logo (e.g. 'TU GRAZ'). None = hidden."""

OVERRIDE_HEADER_TEXT_LINE2 = None
"""Second line of institution text shown in the navbar (e.g. 'REPOSITORY'). None = hidden."""

OVERRIDE_HEADER_TEXT_LINE3 = None
"""Third line of institution text shown in the navbar (e.g. 'LIBRARY & ARCHIVES'). None = hidden."""

OVERRIDE_HEADER_LINKS: list[dict] = []
"""Extra links in the top navigation bar, after the Help menu.

Each link is a dict. ``roles`` and ``visible`` are optional and restrict
who sees the link, see ``invenio_override.visibility``::

    OVERRIDE_HEADER_LINKS = [
        {
            "text": "Archive",
            "url": "/archive",
            "roles": ["archive-manager"],
            "visible": "can_archive",
        },
    ]
"""

OVERRIDE_VISIBILITY_RULES: dict[str, Callable[[], bool]] = {
    "show_publications": show_publications,
    "can_upload_publications": can_upload_publications,
    "can_upload_oer": can_upload_oer,
    "is_curator": is_curator,
}
"""Visibility rules by name, see ``invenio_override.visibility``.

A rule is a no-argument callable returning bool. Config driven entries
(like OVERRIDE_HEADER_LINKS and OVERRIDE_DASHBOARD_ENTRIES) reference a
rule by name with their ``visible`` key; unknown names fail closed, the
entry stays hidden. The default holds the rules of the default dashboard
entries. An instance extends it in its own configuration::

    from invenio_override.config import OVERRIDE_VISIBILITY_RULES
    from invenio_override.visibility import menu_rule

    OVERRIDE_VISIBILITY_RULES = {
        **OVERRIDE_VISIBILITY_RULES,
        "can_archive": can_archive,
        # whoever sees the "New community" entry of the "+" menu
        "can_create_community": menu_rule("plus.community"),
    }

``menu_rule`` follows a menu entry registered with Flask-Menu, including
its ``visible_when``, so an entry can share the permission check of a
menu entry the instance or a module registers anyway.
"""

OVERRIDE_FOOTER_BACKGROUND = None
"""CSS background color for the footer (e.g. '#4a4a4a'). None = use @footerBottomBackground from variables.less."""

OVERRIDE_FOOTER_FG_COLOR = None
"""CSS text/foreground color for the footer (e.g. '#ffffff'). None = use @footerGrey from variables.less."""

OVERRIDE_FOOTER_LOGO_FILTER = None
"""CSS filter applied to partner logos in the footer bottom bar.
None = no filter (logos display with natural colors).
Use 'brightness(0) invert(1)' for white logos on dark backgrounds.
"""

OVERRIDE_FOOTER_DIVIDER_COLOR = None
"""CSS color for the horizontal divider in the footer bottom bar. None = rgba(0,0,0,0.1)."""

OVERRIDE_FOOTER_LOGOS = None
"""Partner logos shown in the footer bottom bar.
None = show the default SharedRDM partner logos.
Set to a list of dicts to override: [{url, src (static path), alt, [title], [large (bool)]}]
"""

OVERRIDE_FOOTER_LINKS = {}
"""Footer link columns. Dict of column_title -> list of link dicts.

Each link dict has keys: label, url (optional), title (optional),
external (optional bool), icon (optional str).

Example::

    OVERRIDE_FOOTER_LINKS = {
        "Repository": [
            {"label": "Documentation", "url": "https://docs.example.com", "external": True},
            {"label": "Search Guide", "url": "/help/search"},
        ],
    }
"""

OVERRIDE_BASE_TEMPLATE = "invenio_override/base.html"
"""Default base template"""

BASE_TEMPLATE = "invenio_override/page.html"
"""App-wide base template — adds the FOUC guard on top of invenio-app-rdm's page base."""

THEME_BASE_TEMPLATE = "invenio_override/page.html"
"""Keep THEME_BASE_TEMPLATE in sync with BASE_TEMPLATE."""

OVERRIDE_ACCOUNT_BASE = "invenio_override/accounts/accounts_base.html"
"""Default account base template"""

OVERRIDE_RESOURCE_OVERVIEW = False
"""Resource overview section"""

OVERRIDE_AUTHENTICATED_ROLE = "authenticated"
"""Special role to determine if current user is externally authenticated."""

OVERRIDE_SAML_INSTITUTION = "TUGRAZ"
"""Text to show for SAML signup option"""

# ============================================================================
# Branding and UI Customization
# ============================================================================
OVERRIDE_OAUTH_ICON = "images/icon_use.png"
"""Icon used in login page for oauth apps."""

OVERRIDE_SAML_ICON = "images/icon_use.png"
"""Icon used in login page for SAML IDPs."""

OVERRIDE_EDUGAIN_ICON = "icons/eduGAIN-FavIcon-transparent.png"
"""Icon used for EDUGAIN login option."""

OVERRIDE_CONTACT_FORM = False
"""Enable/Disable Contact form."""

OVERRIDE_CONTACT_FORM_BUNDLE = None
"""Webpack bundle that activates the contact form """

OVERRIDE_NOTICES_TEMPLATE = None
"""Template rendered for user notices """

# ============================================================================
# Production and Shibboleth Configuration
# ============================================================================
OVERRIDE_PRODUCTION = False
"""Production environment.

    Can also be set as an environment variable in a .env file. Then the name
    has to be 'INVENIO_OVERRIDE_PRODUCTION'.
"""

OVERRIDE_INSTANCE_TYPE = "production"
"""Type of the instance. Controls the banner shown at the top of every page.

Available values:
- ``production``: no banner shown
- ``test``: yellow banner
- ``demo``: orange banner
"""

# ============================================================================
# Routing Configuration
# ============================================================================
OVERRIDE_ROUTES = {
    "index": "/",
    "comingsoon": "/comingsoon",
}

OVERRIDE_LOGO = "images/inveniordm-tail.svg"
"""override logo"""

# TODO: fix it
OVERRIDE_FAVICON = "favicon.ico"
"""override favicon"""

OVERRIDE_SHIBBOLETH = False
"""Set True if SAML is configured"""

# Invenio-Communities - Restrict Community Creation
# ============================================================================
OVERRIDE_COMMUNITIES_RESTRICT_CREATION = False
OVERRIDE_COMMUNITIES_CREATE_ROLES = ["community-creator"]

# ============================================================================
# Theme and Templates
# See https://invenio-theme.readthedocs.io/en/latest/configuration.html
# ============================================================================

OVERRIDE_SUPPORT_EMAIL = ""
"""Support email shown on the error page. Empty string hides the contact link."""

THEME_500_TEMPLATE = "invenio_override/default_error.html"
"""Template used for unhandled server errors."""

THEME_SEARCHBAR = False
"""Enable or disable the header search bar."""

THEME_HEADER_TEMPLATE = "invenio_override/header.html"
"""header template"""

THEME_FRONTPAGE = False
"""Use default frontpage."""

THEME_HEADER_LOGIN_TEMPLATE = "invenio_override/accounts/header_login.html"
"""login page header"""

THEME_FOOTER_TEMPLATE = "invenio_override/footer.html"
"""footer template"""

# ============================================================================
# Invenio-Accounts Configuration
# See https://invenio-accounts.readthedocs.io/en/latest/configuration.html
# ============================================================================
# COVER_TEMPLATE = 'invenio_override/accounts/accounts_base.html'
"""Cover page template for login and sign up pages."""

SECURITY_LOGIN_USER_TEMPLATE = "invenio_override/accounts/login_user.html"
"""Login template"""

OAUTHCLIENT_LOGIN_USER_TEMPLATE = "invenio_override/accounts/login_user.html"
"""Prevent invenio-oauthclient from wrapping the login template with its own."""

SECURITY_REGISTER_USER_TEMPLATE = "invenio_override/accounts/register_user.html"
"""Sigup template"""

# ============================================================================
# Invenio-app-rdm
# See https://invenio-app-rdm.readthedocs.io/en/latest/configuration.html
# ============================================================================
SEARCH_UI_HEADER_TEMPLATE = "invenio_override/header.html"
"""Search page's header template."""

DEPOSITS_HEADER_TEMPLATE = "invenio_override/header.html"
"""Deposits header page's template."""

THEME_FRONTPAGE_TEMPLATE = "invenio_override/frontpage.html"
"""Frontpage template."""

# ============================================================================
# Invenio-rdm-records
# ============================================================================
# See https://invenio-rdm-records.readthedocs.io/en/latest/configuration.html
# Uncomment below to override records landingpage.
# from invenio_rdm_records.config import RECORDS_UI_ENDPOINTS
# RECORDS_UI_ENDPOINTS["recid"].update(
#     template="invenio_override/record_landing_page.html"
# )
# """override the default record landing page"""

# ============================================================================
# Localization and I18N
# See https://invenio-i18n.readthedocs.io/en/latest/configuration.html
# ============================================================================
BABEL_DEFAULT_LOCALE = "en"
# Default time zone
BABEL_DEFAULT_TIMEZONE = "Europe/Vienna"
# Other supported languages (do not include BABEL_DEFAULT_LOCALE in list).
I18N_LANGUAGES = [("de", _("German"))]

# ============================================================================
# Mail Configuration
# See https://invenio-mail.readthedocs.io/en/latest/configuration.html
# ============================================================================
MAIL_SERVER = "localhost"
"""Domain ip where mail server is running."""

SECURITY_EMAIL_SENDER = "info@example.com"
"""Email address used as sender of account registration emails."""
"""Domain name should match the domain used in web server."""

SECURITY_EMAIL_SUBJECT_REGISTER = _("Welcome to The Repository!")
"""Email subject for account registration emails."""

MAIL_SUPPRESS_SEND = True
"""Enable email sending by default.

Set this to False when sending actual emails.
"""
# ============================================================================
# Invenio User Profiles
# See https://invenio-userprofiles.readthedocs.io/en/latest/configuration.html
# ============================================================================
USERPROFILES_EXTEND_SECURITY_FORMS = True
"""Set True in order to register user_profile.

This also forces user to add username and fullname
when register.
"""

USERPROFILES_EMAIL_ENABLED = True
"""Exclude the user email in the profile form."""

USERPROFILES_READ_ONLY = True
"""Allow users to change profile info (name, email, etc...)."""

# ============================================================================
# Invenio-saml
# See https://invenio-saml.readthedocs.io/en/latest/configuration.html
# ============================================================================
SSO_SAML_IDPS = {}
"""Configuration of IDPS. Actual values can be find in to invenio.cfg file"""

SSO_SAML_DEFAULT_BLUEPRINT_PREFIX = "/shibboleth"
"""Base URL for the extensions endpoint."""

SSO_SAML_DEFAULT_METADATA_ROUTE = "/metadata/<idp>"
"""URL route for the metadata request."""
"""This is also SP entityID https://domain/shibboleth/metadata/<idp>"""

SSO_SAML_DEFAULT_SSO_ROUTE = "/login/<idp>"
"""URL route for the SP login."""

SSO_SAML_DEFAULT_ACS_ROUTE = "/authorized/<idp>"
"""URL route to handle the IdP login request."""

SSO_SAML_DEFAULT_SLO_ROUTE = "/slo/<idp>"
"""URL route for the SP logout."""

SSO_SAML_DEFAULT_SLS_ROUTE = "/sls/<idp>"
"""URL route to handle the IdP logout request."""

# ============================================================================
# Invenio Accounts
# See https://invenio-accounts.readthedocs.io/en/latest/configuration.html
# ============================================================================
ACCOUNTS_LOCAL_LOGIN_ENABLED = True
"""Allow local login."""

SECURITY_CHANGEABLE = False
"""Allow password change by users."""

SECURITY_RECOVERABLE = False
"""Allow password recovery by users."""

SECURITY_REGISTERABLE = False
""""Allow users to register.

With this variable set to "False" users will not be
able to register, or to navigate to /sigup page.
"""

SECURITY_CONFIRMABLE = False
"""Allow user to confirm their email address.

Instead user will get a welcome email.
"""

SECURITY_LOGIN_WITHOUT_CONFIRMATION = False
"""Require users to confirm email before being able to login."""

# =====================================================================
# Flask-Security
# See https://pythonhosted.org/Flask-Security/configuration.html
# =====================================================================
SECURITY_EMAIL_PLAINTEXT = True
"""Render email content as plaintext."""

SECURITY_EMAIL_HTML = False
"""Render email content as HTML."""


ACCOUNTS = True
"""Tells if the templates should use the accounts module.

If False, you won't be able to login via the web UI.

Instead if you have a overriden template somewhere in your config.py:
like this:
SECURITY_LOGIN_USER_TEMPLATE = 'invenio_override/accounts/login.html'
then you can remove this condition from header_login.htm:
{%- if config.ACCOUNTS %}
to render your overriden login.html
"""

# =====================================================================
# Accounts
# Actual values can be find in to invenio.cfg file
#: Recaptcha public key (change to enable).
# =====================================================================
RECAPTCHA_PUBLIC_KEY = None
#: Recaptcha private key (change to enable).
RECAPTCHA_PRIVATE_KEY = None

# =====================================================================
# invenio-rdm-records
# See https://invenio-rdm-records.readthedocs.io/en/latest/configuration.html
# =====================================================================
RDM_RECORDS_USER_FIXTURE_PASSWORDS = {"info@tugraz.at": None}
"""Overrides for the user fixtures' passwords.
The password set for a user fixture in this dictionary overrides the
password set in the ``users.yaml`` file. This can be used to set custom
passwords for the fixture users (of course, this has to be configured
before the fixtures are installed, e.g. by setting up the services).
If ``None`` or an empty string is configured in this dictionary, then the
password from ``users.yaml`` will be used. If that is also absent, a password
will be generated randomly.
"""

DATACITE_FORMAT = "{prefix}/{id}"
"""Customize the generated DOI string."""

DATACITE_DATACENTER_SYMBOL = ""
""""The OAI-PMH server's metadata format oai_datacite
that allows you to harvest record from InvenioRDM in DataCite XML needs
to be configured with your DataCite data center symbol.
This is only required if you want your records to be harvestable in DataCite XML format.
"""

SQLALCHEMY_ECHO = False
"""Enable to see all SQL queries."""

SQLALCHEMY_ENGINE_OPTIONS = {
    "pool_pre_ping": False,
    "pool_recycle": 3600,
    # set a more agressive timeout to ensure http requests don't wait for long
    "pool_timeout": 10,
}
"""SQLAlchemy engine options.

This is used to configure for instance the database connection pool.
Specifically for connection pooling the following options below are relevant.
Note, that the connection pool settings have to be aligned with:

1. your database server's max allowed connections settings, and
2. your application deployment (number of processes/threads)

**Disconnect handling**

Note, it's possible that a connection you get from the connection pool is no
longer open. This happens if e.g. the database server was restarted or the
server has a timeout that closes the connection. In these case you'll see an
error similar to::

    psycopg2.OperationalError: server closed the connection unexpectedly
        This probably means the server terminated abnormally
        before or while processing the request.

The errors can be avoided by using the ``pool_pre_ping`` option, which will
ensure the connection is open first by issuing a ``SELECT 1``. The pre-ping
feature however, comes with a performance penalty, and thus it may be better
to first try adjusting the ``pool_recyle`` to ensure connections are closed and
reopened regularly.

... code-block:: python

    SQLALCHEMY_ENGINE_OPTIONS = dict(
        # enable the connection pool "pre-ping" feature that tests connections
        # for liveness upon each checkout.
        pool_pre_ping=True,

        # the number of connections to allow in connection pool "overflow",
        # that is connections that can be opened above and beyond the
        # pool_size setting
        max_overflow=10,

        # the number of connections to keep open inside the connection
        pool_size=5,

        # recycle connections after the given number of seconds has passed.
        pool_recycle=3600,

        # number of seconds to wait before giving up on getting a connection
        # from the pool
        pool_timeout=30,

    )

See https://docs.sqlalchemy.org/en/latest/core/engines.html.
"""

# ============================================================================
# Redis (cache)
# Cache / Redis Configurations
# ============================================================================
RATELIMIT_AUTHENTICATED_USER = "25000 per hour;1000 per minute"
"""Increase defaults for authenticated users."""

RATELIMIT_GUEST_USER = "5000 per hour;500 per minute"
"""Increase defaults for guest users."""

SESSION_COOKIE_SAMESITE = "Strict"
"""Sets cookie with the samesite flag to 'Strict' by default."""

OVERRIDE_DASHBOARD_ENTRIES: list[DashboardEntry] = [
    DashboardEntry(
        key="uploads",
        title=_("Research Results"),
        description=_("Your deposited research results"),
        icon="file alternate outline",
        url="/me/uploads",
    ),
    DashboardEntry(
        key="publications",
        title=_("Publications"),
        description=_("Your deposited publications"),
        icon="book",
        url="/publications/uploads",
        visible="show_publications",
    ),
    DashboardEntry(
        key="educational-resources",
        title=_("Educational Resources"),
        description=_("Your openly licensed educational materials"),
        icon="graduation cap",
        url="/oer/uploads",
        visible="can_upload_oer",
    ),
    DashboardEntry(
        key="requests",
        title=_("Requests"),
        description=_("Check for incoming notifications and assignments"),
        icon="tasks",
        url="/me/requests",
    ),
    DashboardEntry(
        key="curations",
        title=_("Curation Requests"),
        description=_("Review and manage curation submissions"),
        icon="clipboard check",
        url="/curations/overview",
        visible="is_curator",
    ),
    DashboardEntry(
        key="upload-dataset",
        title=_("Upload Research Result"),
        description=_("Deposit research data, software, preprints and more"),
        icon="database",
        url="/uploads/new",
        highlight=True,
        divider_before=True,
    ),
    DashboardEntry(
        key="upload-publication",
        title=_("Upload Publication"),
        description=_("Deposit a publication"),
        icon="book",
        url="/publications/uploads/new",
        highlight=True,
        visible="can_upload_publications",
    ),
    DashboardEntry(
        key="upload-educational-resource",
        title=_("Upload Educational Resource"),
        description=_("Deposit an educational resource"),
        icon="graduation cap",
        url="/oer/uploads/new",
        highlight=True,
        visible="can_upload_oer",
    ),
]
"""Entries of the Dashboard menu and tiles of the dashboard overview page.

Both read this one list, in its order. The default is the set the package
has always shown; the publication, educational resource and curation
entries use rules from ``OVERRIDE_VISIBILITY_RULES``. An instance changes
the list in its own configuration, e.g. drops one entry and adds one for
a role::

    from invenio_override.config import OVERRIDE_DASHBOARD_ENTRIES
    from invenio_override.dashboard import DashboardEntry

    OVERRIDE_DASHBOARD_ENTRIES = [
        entry for entry in OVERRIDE_DASHBOARD_ENTRIES if entry.key != "uploads"
    ] + [
        DashboardEntry(
            key="upload-guide",
            title="Upload guide",
            description="How to prepare your data",
            icon="book",
            url="/upload-guide",
            roles=("researcher",),
        ),
    ]
"""
