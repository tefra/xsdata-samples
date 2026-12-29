from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .bed_type_enumeration import BedTypeEnumeration
from .spot_equipment_version_structure import SpotEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BedEquipmentVersionStructure(SpotEquipmentVersionStructure):
    """
    Type for a BED EQUIPMENT.

    Attributes:
        bed_type: Length of bed back from seat bottom.
        is_stowable: Whether bed can be stowed away when not in use.
        headroom: Length of bed back from seat bottom.
        bed_length: UsableLength of bed back from seat bottom.
    """

    class Meta:
        name = "BedEquipment_VersionStructure"

    bed_type: BedTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "BedType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_stowable: bool | None = field(
        default=None,
        metadata={
            "name": "IsStowable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    headroom: Decimal | None = field(
        default=None,
        metadata={
            "name": "Headroom",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    bed_length: Decimal | None = field(
        default=None,
        metadata={
            "name": "BedLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
