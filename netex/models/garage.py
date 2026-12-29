from __future__ import annotations

from dataclasses import dataclass, field

from .garage_version_structure import GarageVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Garage(GarageVersionStructure):
    """
    A facility used for parking and maintaining vehicles.

    PARKING POINTs in a GARAGE are called GARAGE POINTs.

    Attributes:
        id: Identifier of GARAGE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
