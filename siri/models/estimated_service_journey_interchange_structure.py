from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime, XmlDuration

from siri.models.connecting_journey_ref_structure import (
    ConnectingJourneyRefStructure,
)
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.empty_type import EmptyType
from siri.models.extensions_1 import Extensions1
from siri.models.interchange_ref import InterchangeRef
from siri.models.interchange_status_enumeration import (
    InterchangeStatusEnumeration,
)
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.will_wait_structure import WillWaitStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedServiceJourneyInterchangeStructure:
    """
    Type for Estimated SERVICE JOURNEY INTERCHANGE.

    :ivar choice:
    :ivar interchange_status: Whether this interchange is planned,
        updated, additional or cancelled. (since SIRI 2.1)
    :ivar will_not_wait_or_will_wait:
    :ivar expected_arrival_time_of_feeder: Time at which feeder VEHICLE
        is expected to arrive. (since SIRI 2.1)
    :ivar expected_departure_time_of_distributor: Time at which
        distributor VEHICLE is expected to depart. (since SIRI 2.0)
    :ivar connection_monitoring: Whether connection monitoring is active
        or not for this connection. (since SIRI 2.0)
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

    choice: list[
        InterchangeRef
        | str
        | ConnectionLinkRefStructure
        | EstimatedServiceJourneyInterchangeStructure.FeederJourneyRef
        | EstimatedServiceJourneyInterchangeStructure.FeederArrivalStopRef
        | EstimatedServiceJourneyInterchangeStructure.FeederVisitNumber
        | EstimatedServiceJourneyInterchangeStructure.FeederStopOrder
        | EstimatedServiceJourneyInterchangeStructure.AimedArrivalTimeOfFeeder
        | EstimatedServiceJourneyInterchangeStructure.DistributorJourneyRef
        | EstimatedServiceJourneyInterchangeStructure.DistributorDepartureStopRef
        | EstimatedServiceJourneyInterchangeStructure.DistributorVisitNumber
        | EstimatedServiceJourneyInterchangeStructure.DistributorStopOrder
        | EstimatedServiceJourneyInterchangeStructure.AimedDepartureTimeOfDistributor
        | EstimatedServiceJourneyInterchangeStructure.StaySeated
        | EstimatedServiceJourneyInterchangeStructure.Guaranteed
        | EstimatedServiceJourneyInterchangeStructure.Advertised
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "InterchangeRef",
                    "type": InterchangeRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "InterchangeCode",
                    "type": str,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionLinkRef",
                    "type": ConnectionLinkRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FeederJourneyRef",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.FeederJourneyRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FeederArrivalStopRef",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.FeederArrivalStopRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FeederVisitNumber",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.FeederVisitNumber"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FeederStopOrder",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.FeederStopOrder"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedArrivalTimeOfFeeder",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.AimedArrivalTimeOfFeeder"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DistributorJourneyRef",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.DistributorJourneyRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DistributorDepartureStopRef",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.DistributorDepartureStopRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DistributorVisitNumber",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.DistributorVisitNumber"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DistributorStopOrder",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.DistributorStopOrder"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedDepartureTimeOfDistributor",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.AimedDepartureTimeOfDistributor"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StaySeated",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.StaySeated"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Guaranteed",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.Guaranteed"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Advertised",
                    "type": ForwardRef(
                        "EstimatedServiceJourneyInterchangeStructure.Advertised"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 15,
        },
    )
    interchange_status: InterchangeStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "InterchangeStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    will_not_wait_or_will_wait: EmptyType | WillWaitStructure = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "WillNotWait",
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "WillWait",
                    "type": WillWaitStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
    expected_arrival_time_of_feeder: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedArrivalTimeOfFeeder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_departure_time_of_distributor: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedDepartureTimeOfDistributor",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring: bool | None = field(
        default=None,
        metadata={
            "name": "ConnectionMonitoring",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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

    @dataclass(kw_only=True)
    class FeederJourneyRef(ConnectingJourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class FeederArrivalStopRef(StopPointRefStructure):
        pass

    @dataclass(kw_only=True)
    class FeederVisitNumber:
        value: int = field()

    @dataclass(kw_only=True)
    class FeederStopOrder:
        value: int = field()

    @dataclass(kw_only=True)
    class AimedArrivalTimeOfFeeder:
        value: XmlDateTime = field()

    @dataclass(kw_only=True)
    class DistributorJourneyRef(ConnectingJourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class DistributorDepartureStopRef(StopPointRefStructure):
        pass

    @dataclass(kw_only=True)
    class DistributorVisitNumber:
        value: int = field()

    @dataclass(kw_only=True)
    class DistributorStopOrder:
        value: int = field()

    @dataclass(kw_only=True)
    class AimedDepartureTimeOfDistributor:
        value: XmlDateTime = field()

    @dataclass(kw_only=True)
    class StaySeated:
        value: bool = field(default=False)

    @dataclass(kw_only=True)
    class Guaranteed:
        value: bool = field(default=False)

    @dataclass(kw_only=True)
    class Advertised:
        value: bool = field(default=False)
