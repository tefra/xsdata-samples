from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eligibility_1 import Eligibility1
from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.reservation_type_enum_3 import ReservationTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Assignment:
    maximum_parking_duration: float | None = field(
        default=None,
        metadata={
            "name": "maximumParkingDuration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    minimum_parking_duration: float | None = field(
        default=None,
        metadata={
            "name": "minimumParkingDuration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "parkingAllowed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    reservation: ReservationTypeEnum3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    assignment_validity: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "assignmentValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    exclusively_assigned_for: Eligibility1 | None = field(
        default=None,
        metadata={
            "name": "exclusivelyAssignedFor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    prohibited_for: Eligibility1 | None = field(
        default=None,
        metadata={
            "name": "prohibitedFor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    applicable_for: Eligibility1 | None = field(
        default=None,
        metadata={
            "name": "applicableFor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    assignment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_assignmentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
