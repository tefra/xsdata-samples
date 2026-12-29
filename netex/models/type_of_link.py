from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_link_value_structure import TypeOfLinkValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLink(TypeOfLinkValueStructure):
    """
    A classification of LINKs according to their functional purpose.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
