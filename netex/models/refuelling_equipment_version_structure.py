from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .fuel_type_enumeration import FuelTypeEnumeration
from .place_equipment_version_structure import PlaceEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RefuellingEquipmentVersionStructure(PlaceEquipmentVersionStructure):
    """
    Type for a REFUELLING EQUIPMENT.

    Attributes:
        fuel_types: The list of types of fuel used by a vehicle of the
            type.
        fuel_type: The type of fuel used by a vehicle of the type.
            DEPRECATED -v2.0
    """

    class Meta:
        name = "RefuellingEquipment_VersionStructure"

    fuel_types: Sequence[FuelTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "FuelTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    fuel_type: FuelTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FuelType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
