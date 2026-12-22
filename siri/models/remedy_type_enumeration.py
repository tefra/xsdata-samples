from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class RemedyTypeEnumeration(StrEnum):
    """
    Allowed values for actions to remedy a facility change.
    """

    UNKNOWN = "unknown"
    REPLACE = "replace"
    REPAIR = "repair"
    REMOVE = "remove"
    OTHER_ROUTE = "otherRoute"
    OTHER_LOCATION = "otherLocation"
