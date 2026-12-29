from __future__ import annotations

from dataclasses import dataclass, field

from .point_in_journey_pattern_versioned_child_structure import (
    PointInJourneyPatternVersionedChildStructure,
)
from .scheduled_stop_point_view import ScheduledStopPointView
from .series_presentation_enumeration import SeriesPresentationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePointInPatternVersionedChildStructure(
    PointInJourneyPatternVersionedChildStructure
):
    """
    Type for FARE POINT IN JOURNEY PATTERN.

    Attributes:
        scheduled_stop_point_view:
        abridgement_ranking: Relative ranking for omitting this FARE
            POINT IN JOURNEY PATTERN when presenting an abridged version
            of the series. 1=High - omit first.
        presentation_position: Relative position to be given to name of
            point when presenting it in a list of stops (Left, right
            etc). Allows TAP itinerary to be constructed.
        is_forbidden: Whether use of fare point is forbidden- can be
            used to explicitly exclude certain routings Default is
            false.
        interchange_allowed: Whether interchange to another service is
            allowed at this point. Default is true.
        is_fare_stage: Whether stop is considered to be a fare stage
    """

    class Meta:
        name = "FarePointInPattern_VersionedChildStructure"

    scheduled_stop_point_view: ScheduledStopPointView | None = field(
        default=None,
        metadata={
            "name": "ScheduledStopPointView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    abridgement_ranking: int | None = field(
        default=None,
        metadata={
            "name": "AbridgementRanking",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    presentation_position: SeriesPresentationEnumeration | None = field(
        default=None,
        metadata={
            "name": "PresentationPosition",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_forbidden: bool | None = field(
        default=None,
        metadata={
            "name": "IsForbidden",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    interchange_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "InterchangeAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    is_fare_stage: bool | None = field(
        default=None,
        metadata={
            "name": "IsFareStage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
