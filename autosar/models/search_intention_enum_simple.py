from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SearchIntentionEnumSimple(StrEnum):
    """
    :cvar SEARCH_FOR_ALL_INSTANCES: This value represents the intention
        to search for all instances of the given service.
    :cvar SEARCH_FOR_SPECIFIC_INSTANCE: This value represents the
        intention to search for a specific instance of the given
        service.
    """

    SEARCH_FOR_ALL_INSTANCES = "SEARCH-FOR-ALL-INSTANCES"
    SEARCH_FOR_SPECIFIC_INSTANCE = "SEARCH-FOR-SPECIFIC-INSTANCE"
