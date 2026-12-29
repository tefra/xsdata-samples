from __future__ import annotations

from dataclasses import dataclass

from .type_of_deck_entrance_usage_ref_structure import (
    TypeOfDeckEntranceUsageRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeckEntranceUsageRef(TypeOfDeckEntranceUsageRefStructure):
    """
    Reference to a TYPE OF DECK VEHICLE ENTRANCE USAGE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
