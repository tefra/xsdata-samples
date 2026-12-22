from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.authority_ref_structure import AuthorityRefStructure
from siri.models.changed_points import ChangedPoints
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.line_ref import LineRef
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.service_link_views_structure import ServiceLinkViewsStructure
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyPatternModification:
    """
    :ivar vehicle_journey_ref:
    :ivar direction_of_line_ref: Reference to the direction of the
        VEHICLE JOURNEY
    :ivar line_ref:
    :ivar transport_authority_ref: AUTHORITY to which the VEHICLE
        JOURNEY belongs
    :ivar time_scope: Time scope of the DATED VEHICLE JOURNEY
    :ivar operator_ref: Reference to the OPERATOR of the DATED VEHICLE
        JOURNEY to cancel
    :ivar dated_vehicle_journey_ref: Identification of the DATED VEHICLE
        JOURNEY to cancel
    :ivar changed_points: List of modified points
    :ivar updated_service_links: List of SERVICE LINKs having updated
        shapes in that journey. This is only to provide updated the
        shapes of the journey (as gml:linestring), not to provide
        additional SERVICE LINK (provided through the sequence of CALLS)
    """

    vehicle_journey_ref: VehicleJourneyRef | None = field(
        default=None,
        metadata={
            "name": "VehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_of_line_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionOfLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRef | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    transport_authority_ref: AuthorityRefStructure | None = field(
        default=None,
        metadata={
            "name": "TransportAuthorityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    time_scope: ValidityConditionStructure | None = field(
        default=None,
        metadata={
            "name": "TimeScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    changed_points: ChangedPoints | None = field(
        default=None,
        metadata={
            "name": "ChangedPoints",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    updated_service_links: ServiceLinkViewsStructure | None = field(
        default=None,
        metadata={
            "name": "UpdatedServiceLinks",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
