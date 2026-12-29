from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .private_code import PrivateCode
from .scheduled_stop_point import ScheduledStopPoint
from .scheduled_stop_point_ref import ScheduledStopPointRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopAssignmentVersionStructure(AssignmentVersionStructure):
    """
    Type for a STOP ASSIGNMENT.

    Attributes:
        boarding_use: Whether alignment is for boarding use. Default is
            'true'.
        alighting_use: Whether alignment is for alighting use. Default
            is 'true'.
        private_code: DEPRECATED - use privateCodes. -v2.0
        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point:
        arrives_forwards: Whether VEHICLE or TRAIN arrives at stop
            travelling in a forwards direction, i.e. operational
            orientation. Default is true. +v2.0
        departs_forwards: Whether VEHICLE or TRAIN departs from stop
            travelling in a forwards direction, i.e. operational
            orientation. Default is true.. Default is true. +v2.0
        arrives_from_left: Whether VEHICLE or TRAIN is expected to
            arrive at the QUAY from the left of a bystander facing the
            track edge of the platform. Default is true. +v2.0
        departs_to_right: Whether VEHICLE or TRAIN is expected to depart
            from the QUAY to the right of a bystander facing the track
            edge of the platform. Default is true. +v2.0
    """

    class Meta:
        name = "StopAssignment_VersionStructure"

    boarding_use: bool | None = field(
        default=None,
        metadata={
            "name": "BoardingUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    alighting_use: bool | None = field(
        default=None,
        metadata={
            "name": "AlightingUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point: (
        FareScheduledStopPointRef
        | ScheduledStopPointRef
        | ScheduledStopPoint
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareScheduledStopPointRef",
                    "type": FareScheduledStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledStopPointRef",
                    "type": ScheduledStopPointRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ScheduledStopPoint",
                    "type": ScheduledStopPoint,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    arrives_forwards: bool | None = field(
        default=None,
        metadata={
            "name": "ArrivesForwards",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    departs_forwards: bool | None = field(
        default=None,
        metadata={
            "name": "DepartsForwards",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    arrives_from_left: bool | None = field(
        default=None,
        metadata={
            "name": "ArrivesFromLeft",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    departs_to_right: bool | None = field(
        default=None,
        metadata={
            "name": "DepartsToRight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
