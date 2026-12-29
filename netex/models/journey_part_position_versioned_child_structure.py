from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .journey_part_ref_structure import JourneyPartRefStructure
from .scheduled_stop_point_ref import ScheduledStopPointRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPartPositionVersionedChildStructure(VersionedChildStructure):
    """
    Type for JOURNEY PART POSITION.

    Attributes:
        parent_journey_part_ref: Reference to parent of which this is
            part. If given by context does not need to be stated.
        scheduled_stop_point_ref:
        position_in_train: Position of JOURNEY PART in TRAIN - from
            specified SCHEDULED STOP POINT until otherwise stated.
        order: Order of JOURNEY PART POSITION within JOURNEY PART. -v2.0
    """

    class Meta:
        name = "JourneyPartPosition_VersionedChildStructure"

    parent_journey_part_ref: JourneyPartRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentJourneyPartRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    scheduled_stop_point_ref: Sequence[
        FareScheduledStopPointRef | ScheduledStopPointRef
    ] = field(
        default_factory=list,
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
            "min_occurs": 1,
        },
    )
    position_in_train: int = field(
        metadata={
            "name": "PositionInTrain",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
