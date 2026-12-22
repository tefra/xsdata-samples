from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.train_component_ref import TrainComponentRef
from siri.models.train_ref import TrainRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PassageBetweenTrainsStructure:
    """
    Indicates whether passengers have access to adjacent TRAINs or TRAIN
    COMPONENTs within a COMPOUND TRAIN, i.e., whether passage between those
    wagons/coaches is possible. (since SIRI 2.1).
    """

    train_ref: TrainRef = field(
        metadata={
            "name": "TrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    train_component_ref: TrainComponentRef | None = field(
        default=None,
        metadata={
            "name": "TrainComponentRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    passage_is_possible: bool = field(
        metadata={
            "name": "PassageIsPossible",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
