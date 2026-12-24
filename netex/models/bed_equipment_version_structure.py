from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .bed_type_enumeration import BedTypeEnumeration
from .spot_equipment_version_structure import SpotEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BedEquipmentVersionStructure(SpotEquipmentVersionStructure):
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
