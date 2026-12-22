from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ConnectionLinksDetailEnumeration(StrEnum):
    """
    Detail Levels for CONNECTION LINKs Discovery Request. (since SIRI 2.0).

    :cvar MINIMUM: Return only the name and identifier of the connection
        link.
    :cvar NORMAL: Return name, identifier of the connection link and
        connected stops's identifiers.
    :cvar FULL: Return all available data for each connection link.
    """

    MINIMUM = "minimum"
    NORMAL = "normal"
    FULL = "full"
