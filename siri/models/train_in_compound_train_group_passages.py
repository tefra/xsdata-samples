from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.passage_between_trains_structure import (
    PassageBetweenTrainsStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainInCompoundTrainGroupPassages:
    class Meta:
        global_type = False

    passage_between_trains: list[PassageBetweenTrainsStructure] = field(
        default_factory=list,
        metadata={
            "name": "PassageBetweenTrains",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
