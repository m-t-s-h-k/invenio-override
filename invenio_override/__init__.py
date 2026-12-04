# SPDX-FileCopyrightText: 2020-2026 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""invenio module for sharedRDM theme."""

from .ext import InvenioOverride

__version__ = "1.3.2+unigraz"

__all__ = (
    "InvenioOverride",
    "__version__",
)
