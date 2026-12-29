from __future__ import annotations

from dataclasses import dataclass, field

from .interchanging_version_structure import InterchangingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Interchanging(InterchangingVersionStructure):
    """
    Limitations on making changes within a trip.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
