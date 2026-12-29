from __future__ import annotations

from dataclasses import dataclass, field

from .dead_run_endpoint_structure import DeadRunEndpointStructure
from .dead_run_type_enumeration import DeadRunTypeEnumeration
from .direction_type import DirectionType
from .flexible_line_ref import FlexibleLineRef
from .group_of_services_refs_rel_structure import (
    GroupOfServicesRefsRelStructure,
)
from .line_ref import LineRef
from .operator_ref import OperatorRef
from .train_number_refs_rel_structure import TrainNumberRefsRelStructure
from .vehicle_journey_version_structure import VehicleJourneyVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeadRunVersionStructure(VehicleJourneyVersionStructure):
    """
    Type for DEAD RUN.

    Attributes:
        operator_ref:
        line_ref:
        direction_type:
        groups_of_services: GROUPS OF SERVICEs to which a DEAD RUN
            belongs.
        train_numbers: TRAIN NUMBERs -= derived through JOURNEY PARTs of
            a JOURNEY - for a multi-part JOURNEY only.
        origin: Origin for DEAD RUN. Can be Derived from JOURNEY
            PATTERN.
        destination: Destination for DEAD RUN. Can be derived from
            JOURNEY PATTERN.
        dead_run_type: Type of DEAD RUN.
    """

    class Meta:
        name = "DeadRun_VersionStructure"

    operator_ref: OperatorRef | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    line_ref: FlexibleLineRef | LineRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FlexibleLineRef",
                    "type": FlexibleLineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    direction_type: DirectionType | None = field(
        default=None,
        metadata={
            "name": "DirectionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    groups_of_services: GroupOfServicesRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "groupsOfServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_numbers: TrainNumberRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "trainNumbers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    origin: DeadRunEndpointStructure | None = field(
        default=None,
        metadata={
            "name": "Origin",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    destination: DeadRunEndpointStructure | None = field(
        default=None,
        metadata={
            "name": "Destination",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    dead_run_type: DeadRunTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "DeadRunType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
