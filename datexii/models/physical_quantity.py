from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.physical_quantity_fault import PhysicalQuantityFault
from datexii.models.source import Source

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class PhysicalQuantity:
    forecast: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_equipment_type_used: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "measurementEquipmentTypeUsed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    pertinent_location: LocationReference | None = field(
        default=None,
        metadata={
            "name": "pertinentLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    physical_quantity_fault: list[PhysicalQuantityFault] = field(
        default_factory=list,
        metadata={
            "name": "physicalQuantityFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    source: Source | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    information_manager_override: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManagerOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    physical_quantity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_physicalQuantityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
