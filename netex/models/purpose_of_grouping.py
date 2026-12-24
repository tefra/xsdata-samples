from __future__ import annotations

from dataclasses import dataclass, field

from .purpose_of_grouping_value_structure import (
    PurposeOfGroupingValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PurposeOfGrouping(PurposeOfGroupingValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
