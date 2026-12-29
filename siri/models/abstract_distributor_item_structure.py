from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_item_structure import AbstractItemStructure
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.interchange_journey_structure import (
    InterchangeJourneyStructure,
)
from siri.models.interchange_ref_structure import InterchangeRefStructure
from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractDistributorItemStructure(AbstractItemStructure):
    """
    Type for an SERVICE JOURNEY INTERCHANGE Activity.

    :ivar interchange_ref: Reference to the SERVICE JOURNEY INTERCHANGE
        between two journeys for which data is being returned.
    :ivar connection_link_ref: Reference to the CONNECTION link or
        ACCESS ZONE for which data is to be returned and at which
        SERVICE JOURNEY INTERCHANGE takes place. A reference associated
        with known feeder arrival and distributor departure STOP POINTs.
    :ivar stop_point_ref: Reference to a STOP POINT within CONNECTION
        link from which distributor leaves.

        Reference to a STOP POINT.
    :ivar distributor_visit_number: Order of visit to a stop within
        JOURNEY PATTERN of distributor VEHICLE JOURNEY.
    :ivar distributor_order: For implementations for which Order is not
        used for VisitNumber, (i.e. if VisitNumberIsOrder is false) then
        Order can be used to associate the Order as well if useful for
        translation.
    :ivar distributor_journey: Information about the connecting
        Distributor (fetcher) VEHICLE JOURNEY.
    :ivar feeder_vehicle_journey_ref: Reference to a feeder VEHICLE
        JOURNEY or journeys for which the Distributor (fetcher) will
        wait.
    """

    interchange_ref: InterchangeRefStructure | None = field(
        default=None,
        metadata={
            "name": "InterchangeRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_link_ref: ConnectionLinkRefStructure = field(
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_visit_number: int | None = field(
        default=None,
        metadata={
            "name": "DistributorVisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_order: int | None = field(
        default=None,
        metadata={
            "name": "DistributorOrder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_journey: InterchangeJourneyStructure = field(
        metadata={
            "name": "DistributorJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    feeder_vehicle_journey_ref: list[FramedVehicleJourneyRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "FeederVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
