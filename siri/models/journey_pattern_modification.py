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
    choice: list[
        VehicleJourneyRef
        | DirectionRefStructure
        | LineRef
        | AuthorityRefStructure
        | ValidityConditionStructure
        | OperatorRefStructure
        | FramedVehicleJourneyRefStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DirectionOfLineRef",
                    "type": DirectionRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TransportAuthorityRef",
                    "type": AuthorityRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TimeScope",
                    "type": ValidityConditionStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": FramedVehicleJourneyRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )
    changed_points_or_updated_service_links: (
        ChangedPoints | ServiceLinkViewsStructure
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ChangedPoints",
                    "type": ChangedPoints,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "UpdatedServiceLinks",
                    "type": ServiceLinkViewsStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
