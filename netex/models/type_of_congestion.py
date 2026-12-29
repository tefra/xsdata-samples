from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_congestion_value_structure import TypeOfCongestionValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCongestion(TypeOfCongestionValueStructure):
    """
    A classification of CONGESTIONs according to their functional purpose.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
