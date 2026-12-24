from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.demand_table import DemandTable
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_status_1 import FacilityStatus1
from datexii.models.occupancy import Occupancy
from datexii.models.operating_pattern_status import OperatingPatternStatus
from datexii.models.parking_conditions_enum_2 import ParkingConditionsEnum2
from datexii.models.parking_fault_enum_2 import ParkingFaultEnum2
from datexii.models.parking_route_status import ParkingRouteStatus
from datexii.models.status_validity import StatusValidity
from datexii.models.supply import Supply
from datexii.models.winter_equipment_management_type_enum_2 import (
    WinterEquipmentManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingStatusInformation(FacilityStatus1):
    queueing_time: float | None = field(
        default=None,
        metadata={
            "name": "queueingTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_conditions: ParkingConditionsEnum2 | None = field(
        default=None,
        metadata={
            "name": "parkingConditions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    blurred_availability: bool | None = field(
        default=None,
        metadata={
            "name": "blurredAvailability",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_fault: list[ParkingFaultEnum2] = field(
        default_factory=list,
        metadata={
            "name": "parkingFault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    winter_equipment_management_type: list[
        WinterEquipmentManagementTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "winterEquipmentManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_route_status: list[ParkingRouteStatus] = field(
        default_factory=list,
        metadata={
            "name": "parkingRouteStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy: Occupancy | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    status_validity: StatusValidity | None = field(
        default=None,
        metadata={
            "name": "statusValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern_status: list[OperatingPatternStatus] = field(
        default_factory=list,
        metadata={
            "name": "operatingPatternStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    supply: Supply | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    demand_table: DemandTable | None = field(
        default=None,
        metadata={
            "name": "demandTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_status_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingStatusInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
