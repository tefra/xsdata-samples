from __future__ import annotations

from dataclasses import dataclass, field

from .subscribing_version_structure import SubscribingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Subscribing(SubscribingVersionStructure):
    """
    Parameters relating to paying by Subscribing for a product. +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
