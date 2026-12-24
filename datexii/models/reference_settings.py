from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.predefined_location_group_versioned_reference_2 import (
    PredefinedLocationGroupVersionedReference2,
)
from datexii.models.traffic_status_enum_2 import TrafficStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class ReferenceSettings:
    predefined_location_group_reference: PredefinedLocationGroupVersionedReference2 = field(
        metadata={
            "name": "predefinedLocationGroupReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    traffic_status_default: TrafficStatusEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficStatusDefault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    reference_settings_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_referenceSettingsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
