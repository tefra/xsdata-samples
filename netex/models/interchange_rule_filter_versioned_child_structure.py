from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .empty_type_2 import EmptyType2
from .entity_in_version_structure import VersionedChildStructure
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .line_in_direction_ref import LineInDirectionRef
from .lines_in_direction_refs_rel_structure import (
    LinesInDirectionRefsRelStructure,
)
from .operator_ref import OperatorRef
from .point_ref_structure import PointRefStructure
from .scheduled_stop_point_ref import ScheduledStopPointRef
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .service_designator import ServiceDesignator
from .service_journey_ref_structure import ServiceJourneyRefStructure
from .stop_area_ref_structure import StopAreaRefStructure
from .stop_place_ref import StopPlaceRef
from .stop_place_ref_structure import StopPlaceRefStructure
from .taxi_rank_ref import TaxiRankRef
from .time_demand_type_ref import TimeDemandTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InterchangeRuleFilterVersionedChildStructure(VersionedChildStructure):
    """
    Type for INTERCHANGE RULE PARAMETER.

    Attributes:
        operator_ref:
        stop_area_ref: Identifier of a Place at end point of transfer.
        stop_place_ref:
        all_lines_or_lines_in_direction_refs_or_line_in_direction_ref:
        scheduled_stop_point_ref:
        adjacent_stop_point_ref: Prior (feeder) or onwards (distributor)
            SCHEDULED STOP POINT before/after CONNECTION.
        adjacent_stop_place_ref: Prior (feeder) or onwards (distributor)
            SCHEDULED STOP PLACE before/after CONNECTION.
        adjacent_point_ref: Prior (feeder) or onwards (distributor)
            POINT (not necessarily a STOP POINT) before/after
            connection.
        end_stop_point_ref: Identifier of end i.e. origin (feeder) or
            destination (Distributor)(SCHEDULED STOP POINT of
            feeder/distributor JOURNEY.
        time_demand_type_ref:
        service_journey_ref_or_service_designator:
        maximum_interchange_window: Maximum interval for making
            INTERCHANGE.
        transport_mode: Identifier of PT MODE of end Point of TRANSFER .
            Default is all modes.
        order: Order in which to apply filter -v2.0
    """

    class Meta:
        name = "InterchangeRuleFilter_VersionedChildStructure"

    operator_ref: OperatorRef | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_area_ref: StopAreaRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopAreaRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_place_ref: TaxiRankRef | StopPlaceRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TaxiRankRef",
                    "type": TaxiRankRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StopPlaceRef",
                    "type": StopPlaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    all_lines_or_lines_in_direction_refs_or_line_in_direction_ref: Sequence[
        EmptyType2 | LinesInDirectionRefsRelStructure | LineInDirectionRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AllLines",
                    "type": EmptyType2,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "linesInDirectionRefs",
                    "type": LinesInDirectionRefsRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineInDirectionRef",
                    "type": LineInDirectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
    scheduled_stop_point_ref: (
        FareScheduledStopPointRef | ScheduledStopPointRef | None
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
            ),
        },
    )
    adjacent_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "AdjacentStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    adjacent_stop_place_ref: StopPlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "AdjacentStopPlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    adjacent_point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "AdjacentPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "EndStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_demand_type_ref: TimeDemandTypeRef | None = field(
        default=None,
        metadata={
            "name": "TimeDemandTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_journey_ref_or_service_designator: (
        ServiceJourneyRefStructure | ServiceDesignator | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ServiceJourneyRef",
                    "type": ServiceJourneyRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceDesignator",
                    "type": ServiceDesignator,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    maximum_interchange_window: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumInterchangeWindow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "all",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
