from __future__ import annotations

from dataclasses import dataclass, field

from .transport_type_version_structure import TransportTypeVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportType(TransportTypeVersionStructure):
    """
    A classification of any type of VEHICLE according to its properties.

    Attributes:
        id: Identifier of TRANSPORT TYPE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
