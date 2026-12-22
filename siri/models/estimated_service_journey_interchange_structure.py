from __future__ import annotations

from dataclasses import dataclass, field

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

    :ivar interchange_ref:
    :ivar interchange_code: Identifier of ESTIMATED SERVICE JOURNEY
        INTERCHANGE in case it is an addition to the plan. (since SIRI
        2.1)
    :ivar connection_link_ref: Reference to a physical CONNECTION LINK
        over which the SERVICE JOURNEY INTERCHANGE takes place. (since
        SIRI 2.0)
    :ivar feeder_journey_ref: Reference to a connecting feeder VEHICLE
        JOURNEY. (since SIRI 2.0)
    :ivar feeder_arrival_stop_ref: SCHEDULED STOP POINT at which feeder
        journey arrives. Assuming, for example, that the feeder is
        redirected to another QUAY by a dispositive measure in order to
        shorten the transfer time, how do we communicate this change in
        the interchange? If the STOP POINTs are modelled QUAY accurate,
        FeederArrivalStopRef should always reference the STOP POINT of
        the new/expected QUAY (which was transmitted in the ESTIMATED
        VEHICLE JOURNEY). (since SIRI 2.1)
    :ivar feeder_visit_number: Sequence of visit to Feeder stop within
        Feeder JOURNEY PATTERN.
    :ivar feeder_stop_order: For implementations in which the overall
        order is not defined by VISIT NUMBER, i.e. in case
        VisitNumberIsOrder is set to false, ORDER can be used to
        associate the stop order instead. ORDER is also used together
        with VISIT NUMBER in scenarios where an extra CALL is inserted
        as a result of despatching alterations. Because such an extra
        CALL may have the same VisitNumber as another (cancelled) CALL,
        the STOP ORDER is needed. (since SIRI 2.1)
    :ivar aimed_arrival_time_of_feeder: Planned time at which feeder
        VEHICLE is scheduled to arrive. (since SIRI 2.1)
    :ivar distributor_journey_ref: Reference to a connecting distributor
        VEHICLE JOURNEY. (since SIRI 2.0)
    :ivar distributor_departure_stop_ref: SCHEDULED STOP POINT at which
        distributor journey departs. Assuming that the distributor is
        directed to another QUAY (and that STOP POINTs are modelled QUAY
        accurate), DistributorDepartureStopRef should always reference
        the STOP POINT of the new/expected QUAY (which was transmitted
        in the ESTIMATED VEHICLE JOURNEY). (since SIRI 2.1)
    :ivar distributor_visit_number: Sequence of visit to Distributor
        stop within Distributor JOURNEY PATTERN.
    :ivar distributor_stop_order: For implementations in which the
        overall order is not defined by VISIT NUMBER, i.e. in case
        VisitNumberIsOrder is set to false, ORDER can be used to
        associate the stop order instead. ORDER is also used together
        with VISIT NUMBER in scenarios where an extra CALL is inserted
        as a result of despatching alterations. Because such an extra
        CALL may have the same VisitNumber as another (cancelled) CALL,
        the STOP ORDER is needed. (since SIRI 2.1)
    :ivar aimed_departure_time_of_distributor: Planned time at which
        distributor VEHICLE is scheduled to depart. (since SIRI 2.1)
    :ivar stay_seated: Whether the passenger can remain in VEHICLE (i.e.
        BLOCKlinking). Default is 'false': the passenger must change
        vehicles for this connection.
    :ivar guaranteed: Whether the SERVICE JOURNEY INTERCHANGE is
        guaranteed. Default is 'false'; SERVICE JOURNEY INTERCHANGE is
        not guaranteed.
    :ivar advertised: Whether the SERVICE JOURNEY INTERCHANGE is
        advertised as a connection. Default is 'false'.
    :ivar interchange_status: Whether this interchange is planned,
        updated, additional or cancelled. (since SIRI 2.1)
    :ivar will_not_wait: Distributor will not wait, i.e., connection is
        not guaranteed or broken. SIRI 2.0
    :ivar will_wait: Details about how (long) the distributor services
        may be held in order to guarantee the connection. (since SIRI
        2.0)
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

    interchange_ref: InterchangeRef | None = field(
        default=None,
        metadata={
            "name": "InterchangeRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    interchange_code: str | None = field(
        default=None,
        metadata={
            "name": "InterchangeCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_link_ref: ConnectionLinkRefStructure | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_journey_ref: ConnectingJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "FeederJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_arrival_stop_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "FeederArrivalStopRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_visit_number: int | None = field(
        default=None,
        metadata={
            "name": "FeederVisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_stop_order: int | None = field(
        default=None,
        metadata={
            "name": "FeederStopOrder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_arrival_time_of_feeder: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTimeOfFeeder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_journey_ref: ConnectingJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "DistributorJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_departure_stop_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "DistributorDepartureStopRef",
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
    distributor_stop_order: int | None = field(
        default=None,
        metadata={
            "name": "DistributorStopOrder",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_departure_time_of_distributor: XmlDateTime | None = field(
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
    interchange_status: InterchangeStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "InterchangeStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    will_not_wait: EmptyType | None = field(
        default=None,
        metadata={
            "name": "WillNotWait",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    will_wait: WillWaitStructure | None = field(
        default=None,
        metadata={
            "name": "WillWait",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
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
