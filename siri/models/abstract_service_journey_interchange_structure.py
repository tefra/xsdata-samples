from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.aimed_arrival_time_of_feeder import AimedArrivalTimeOfFeeder
from siri.models.aimed_departure_time_of_distributor import (
    AimedDepartureTimeOfDistributor,
)
from siri.models.connection_link_ref import ConnectionLinkRef
from siri.models.distributor_departure_stop_ref import (
    DistributorDepartureStopRef,
)
from siri.models.distributor_ref import DistributorRef
from siri.models.distributor_stop_order import DistributorStopOrder
from siri.models.distributor_visit_number import DistributorVisitNumber
from siri.models.extensions_1 import Extensions1
from siri.models.extra_interchange import ExtraInterchange
from siri.models.feeder_arrival_stop_ref import FeederArrivalStopRef
from siri.models.feeder_ref import FeederRef
from siri.models.feeder_stop_order import FeederStopOrder
from siri.models.feeder_visit_number import FeederVisitNumber
from siri.models.interchange_code import InterchangeCode
from siri.models.interchange_ref import InterchangeRef
from siri.models.reason_for_removal import ReasonForRemoval

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractServiceJourneyInterchangeStructure:
    """
    A planned SERVICE JOURNEY INTERCHANGE between two journeys. (since SIRI
    2.0).

    :ivar interchange_code_or_interchange_ref:
    :ivar connection_link_ref:
    :ivar extra_interchange_or_cancellation:
    :ivar reason_for_removal:
    :ivar feeder_ref:
    :ivar feeder_arrival_stop_ref:
    :ivar feeder_visit_number:
    :ivar feeder_stop_order:
    :ivar aimed_arrival_time_of_feeder:
    :ivar distributor_ref:
    :ivar distributor_departure_stop_ref:
    :ivar distributor_visit_number:
    :ivar distributor_stop_order:
    :ivar aimed_departure_time_of_distributor:
    :ivar stay_seated: Whether the passenger can remain in VEHICLE (i.e.
        BLOCKlinking). Default is 'false': the passenger must change
        vehicles for this connection.
    :ivar guaranteed: Whether the SERVICE JOURNEY INTERCHANGE is
        guaranteed. Default is 'false'; SERVICE JOURNEY INTERCHANGE is
        not guaranteed.
    :ivar advertised: Whether the SERVICE JOURNEY INTERCHANGE is
        advertised as a connection. Default is 'false'.
    :ivar standard_wait_time: Standard wait time for INTERCHANGE. SIRI
        v2,0
    :ivar maximum_wait_time: Maximum time that Distributor will wait for
        Feeder for INTERCHANGE. SIRI v1.0
    :ivar maximum_automatic_wait_time: Maximum automatic wait time that
        Distributor will wait for Feeder for INTERCHANGE. (since SIRI
        2.0)
    :ivar standard_transfer_time: Standard transfer duration for
        INTERCHANGE. SIRI v2,0
    :ivar minimum_transfer_time: Minimum transfer duration for
        INTERCHANGE. SIRI v2,0
    :ivar maximum_transfer_time: Maximum transfer duration for
        INTERCHANGE. SIRI v2,0
    :ivar extensions:
    """

    interchange_code_or_interchange_ref: (
        InterchangeCode | InterchangeRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "InterchangeCode",
                    "type": InterchangeCode,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "InterchangeRef",
                    "type": InterchangeRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    connection_link_ref: ConnectionLinkRef | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extra_interchange_or_cancellation: ExtraInterchange | bool | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExtraInterchange",
                    "type": ExtraInterchange,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Cancellation",
                    "type": bool,
                    "namespace": "http://www.siri.org.uk/siri",
                    "empty_value": "false",
                },
            ),
        },
    )
    reason_for_removal: ReasonForRemoval | None = field(
        default=None,
        metadata={
            "name": "ReasonForRemoval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_ref: FeederRef | None = field(
        default=None,
        metadata={
            "name": "FeederRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_arrival_stop_ref: FeederArrivalStopRef | None = field(
        default=None,
        metadata={
            "name": "FeederArrivalStopRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_visit_number: FeederVisitNumber | None = field(
        default=None,
        metadata={
            "name": "FeederVisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_stop_order: FeederStopOrder | None = field(
        default=None,
        metadata={
            "name": "FeederStopOrder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_arrival_time_of_feeder: AimedArrivalTimeOfFeeder | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTimeOfFeeder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_ref: DistributorRef | None = field(
        default=None,
        metadata={
            "name": "DistributorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_departure_stop_ref: DistributorDepartureStopRef | None = field(
        default=None,
        metadata={
            "name": "DistributorDepartureStopRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_visit_number: DistributorVisitNumber | None = field(
        default=None,
        metadata={
            "name": "DistributorVisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_stop_order: DistributorStopOrder | None = field(
        default=None,
        metadata={
            "name": "DistributorStopOrder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_departure_time_of_distributor: (
        AimedDepartureTimeOfDistributor | None
    ) = field(
        default=None,
        metadata={
            "name": "AimedDepartureTimeOfDistributor",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stay_seated: bool | None = field(
        default=None,
        metadata={
            "name": "StaySeated",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    guaranteed: bool | None = field(
        default=None,
        metadata={
            "name": "Guaranteed",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    advertised: bool | None = field(
        default=None,
        metadata={
            "name": "Advertised",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    standard_wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "StandardWaitTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumWaitTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_automatic_wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumAutomaticWaitTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    standard_transfer_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "StandardTransferTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    minimum_transfer_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumTransferTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_transfer_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumTransferTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
