from __future__ import annotations

from dataclasses import dataclass

from .type_of_deck_entrance_usage_ref_structure import (
    TypeOfDeckEntranceUsageRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeckEntranceUsageRef(TypeOfDeckEntranceUsageRefStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
