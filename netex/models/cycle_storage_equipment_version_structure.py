from __future__ import annotations

from dataclasses import dataclass, field

from .covered_enumeration import CoveredEnumeration
from .cycle_storage_enumeration import CycleStorageEnumeration
from .place_equipment_version_structure import PlaceEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CycleStorageEquipmentVersionStructure(PlaceEquipmentVersionStructure):
    """
    Type for a CYCLE STORAGE EQUIPMENT.

    Attributes:
        number_of_spaces: Number of spaces available.
        cycle_storage_type: Type of storage.
        cage: Whether the parking space is fenced off.
        covered: Whether the parking space is protected from the
            weather.
    """

    class Meta:
        name = "CycleStorageEquipment_VersionStructure"

    number_of_spaces: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfSpaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cycle_storage_type: CycleStorageEnumeration | None = field(
        default=None,
        metadata={
            "name": "CycleStorageType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cage: bool | None = field(
        default=None,
        metadata={
            "name": "Cage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    covered: CoveredEnumeration | None = field(
        default=None,
        metadata={
            "name": "Covered",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
