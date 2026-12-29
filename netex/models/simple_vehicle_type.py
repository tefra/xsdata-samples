from __future__ import annotations

from dataclasses import dataclass, field

from .simple_vehicle_type_version_structure import (
    SimpleVehicleTypeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SimpleVehicleType(SimpleVehicleTypeVersionStructure):
    """
    A classification of personal use vehicles according to their
    properties, +v1.2.2.

    Attributes:
        id: Identifier of PERSONAL TRANSPORT TYPE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
