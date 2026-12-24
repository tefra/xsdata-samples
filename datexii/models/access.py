from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_and_egress import AccessAndEgress
from datexii.models.access_equipment_enum_2 import AccessEquipmentEnum2
from datexii.models.access_road import AccessRoad
from datexii.models.access_type_enum_2 import AccessTypeEnum2
from datexii.models.direction_compass_enum_2 import DirectionCompassEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.identified_area import IdentifiedArea

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Access(IdentifiedArea):
    access_type: AccessTypeEnum2 = field(
        metadata={
            "name": "accessType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    equipment: list[AccessEquipmentEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    orientation: list[DirectionCompassEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_and_egress: AccessAndEgress | None = field(
        default=None,
        metadata={
            "name": "accessAndEgress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    primary_road: list[AccessRoad] = field(
        default_factory=list,
        metadata={
            "name": "primaryRoad",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
