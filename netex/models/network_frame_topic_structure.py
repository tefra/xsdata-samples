from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime

from .closed_timestamp_range_structure import ClosedTimestampRangeStructure
from .composite_frame_ref import CompositeFrameRef
from .driver_schedule_frame_ref import DriverScheduleFrameRef
from .empty_type_2 import EmptyType2
from .entity_in_version_structure import (
    AvailabilityCondition,
    SimpleAvailabilityCondition,
    ValidDuring,
    ValidityCondition,
    ValidityRuleParameter,
    ValidityTrigger,
)
from .fare_frame_ref import FareFrameRef
from .fare_price_frame_ref import FarePriceFrameRef
from .general_frame_ref import GeneralFrameRef
from .infrastructure_frame_ref import InfrastructureFrameRef
from .mobility_journey_frame_ref import MobilityJourneyFrameRef
from .mobility_service_frame_ref import MobilityServiceFrameRef
from .network_filter_by_value_structure import NetworkFilterByValueStructure
from .resource_frame_ref import ResourceFrameRef
from .sales_transaction_frame_ref import SalesTransactionFrameRef
from .service_calendar_frame_ref import ServiceCalendarFrameRef
from .service_frame_ref import ServiceFrameRef
from .site_frame_ref import SiteFrameRef
from .timetable_frame_ref import TimetableFrameRef
from .topic_structure import TopicStructure
from .type_of_frame_ref import TypeOfFrameRef
from .vehicle_schedule_frame_ref import VehicleScheduleFrameRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkFrameTopicStructure(TopicStructure):
    """
    Type for a Data Object Filter Topic.
    """

    choice: (
        EmptyType2
        | NetworkFrameTopicStructure.ChangedSince
        | NetworkFrameTopicStructure.CurrentAt
        | ClosedTimestampRangeStructure
        | NetworkFrameTopicStructure.SelectionValidityConditions
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Current",
                    "type": EmptyType2,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ChangedSince",
                    "type": ForwardRef(
                        "NetworkFrameTopicStructure.ChangedSince"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CurrentAt",
                    "type": ForwardRef("NetworkFrameTopicStructure.CurrentAt"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "HistoricBetween",
                    "type": ClosedTimestampRangeStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "selectionValidityConditions",
                    "type": ForwardRef(
                        "NetworkFrameTopicStructure.SelectionValidityConditions"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    type_of_frame_ref: TypeOfFrameRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfFrameRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice_1: Sequence[
        MobilityJourneyFrameRef
        | MobilityServiceFrameRef
        | SalesTransactionFrameRef
        | FarePriceFrameRef
        | FareFrameRef
        | ServiceFrameRef
        | DriverScheduleFrameRef
        | VehicleScheduleFrameRef
        | TimetableFrameRef
        | SiteFrameRef
        | InfrastructureFrameRef
        | GeneralFrameRef
        | ResourceFrameRef
        | ServiceCalendarFrameRef
        | CompositeFrameRef
        | NetworkFilterByValueStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MobilityJourneyFrameRef",
                    "type": MobilityJourneyFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "MobilityServiceFrameRef",
                    "type": MobilityServiceFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SalesTransactionFrameRef",
                    "type": SalesTransactionFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FarePriceFrameRef",
                    "type": FarePriceFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FareFrameRef",
                    "type": FareFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceFrameRef",
                    "type": ServiceFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DriverScheduleFrameRef",
                    "type": DriverScheduleFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleScheduleFrameRef",
                    "type": VehicleScheduleFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TimetableFrameRef",
                    "type": TimetableFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SiteFrameRef",
                    "type": SiteFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "InfrastructureFrameRef",
                    "type": InfrastructureFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "GeneralFrameRef",
                    "type": GeneralFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ResourceFrameRef",
                    "type": ResourceFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceCalendarFrameRef",
                    "type": ServiceCalendarFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CompositeFrameRef",
                    "type": CompositeFrameRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "NetworkFilterByValue",
                    "type": NetworkFilterByValueStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class SelectionValidityConditions:
        validity_condition_dummy: Sequence[
            SimpleAvailabilityCondition
            | ValidDuring
            | AvailabilityCondition
            | ValidityRuleParameter
            | ValidityTrigger
            | ValidityCondition
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "SimpleAvailabilityCondition",
                        "type": SimpleAvailabilityCondition,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "ValidDuring",
                        "type": ValidDuring,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "AvailabilityCondition",
                        "type": AvailabilityCondition,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "ValidityRuleParameter",
                        "type": ValidityRuleParameter,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "ValidityTrigger",
                        "type": ValidityTrigger,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "ValidityCondition",
                        "type": ValidityCondition,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                ),
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class ChangedSince:
        value: XmlDateTime = field()

    @dataclass(kw_only=True)
    class CurrentAt:
        value: XmlDateTime = field()
