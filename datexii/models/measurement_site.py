from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.location_reference import LocationReference
from datexii.models.measurement_site_index_measurement_specific_characteristics import (
    MeasurementSiteIndexMeasurementSpecificCharacteristics,
)
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementSite:
    measurement_site_record_version_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "measurementSiteRecordVersionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_equipment_reference: str | None = field(
        default=None,
        metadata={
            "name": "measurementEquipmentReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "max_length": 1024,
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
    measurement_site_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "measurementSiteName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_site_number_of_lanes: int | None = field(
        default=None,
        metadata={
            "name": "measurementSiteNumberOfLanes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_site_identification: str | None = field(
        default=None,
        metadata={
            "name": "measurementSiteIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "max_length": 1024,
        },
    )
    measurement_specific_characteristics: list[
        MeasurementSiteIndexMeasurementSpecificCharacteristics
    ] = field(
        default_factory=list,
        metadata={
            "name": "measurementSpecificCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_site_location: LocationReference = field(
        metadata={
            "name": "measurementSiteLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    information_manager_override: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManagerOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_site_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measurementSiteExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
