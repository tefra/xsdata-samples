from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.road_filter_structure import RoadFilterStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeTopicGroupSituationRoadFilter:
    class Meta:
        global_type = False

    road_filter: list[RoadFilterStructure] = field(
        default_factory=list,
        metadata={
            "name": "RoadFilter",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
