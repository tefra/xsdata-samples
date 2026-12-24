from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_pattern import OperatingPattern
from datexii.models.parking_usage_scenario_enum_2 import (
    ParkingUsageScenarioEnum2,
)
from datexii.models.public_event_type_enum_2 import PublicEventTypeEnum2
from datexii.models.truck_parking_dynamic_management_enum_2 import (
    TruckParkingDynamicManagementEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class UsageScenario(OperatingPattern):
    type_value: list[ParkingUsageScenarioEnum2] = field(
        default_factory=list,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    truck_parking_dynamic_management: list[
        TruckParkingDynamicManagementEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "truckParkingDynamicManagement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    event_parking_type: PublicEventTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "eventParkingType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    usage_scenario_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_usageScenarioExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
