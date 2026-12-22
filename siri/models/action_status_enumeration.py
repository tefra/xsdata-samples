from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ActionStatusEnumeration(StrEnum):
    """
    Values for Progress Status.
    """

    OPEN = "open"
    PUBLISHED = "published"
    CLOSED = "closed"
