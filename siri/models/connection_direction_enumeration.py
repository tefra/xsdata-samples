from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ConnectionDirectionEnumeration(StrEnum):
    """
    Values for DIRECTION of CONNECTION link or SERVICE JOURNEY INTERCHANGE.
    """

    TO = "to"
    FROM = "from"
    BOTH = "both"
