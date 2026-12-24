from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticIumprKindEnumSimple(StrEnum):
    """
    :cvar API_BASED: The calculation is based on the usage of an API.
    :cvar OBSERVER_BASED: The calculation is based on the usage of an
        observer.
    """

    API_BASED = "API-BASED"
    OBSERVER_BASED = "OBSERVER-BASED"
