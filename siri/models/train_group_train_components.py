from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.train_component import TrainComponent
from siri.models.train_component_ref import TrainComponentRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainGroupTrainComponents:
    class Meta:
        global_type = False

    train_component_ref_or_train_component: list[
        TrainComponentRef | TrainComponent
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainComponentRef",
                    "type": TrainComponentRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainComponent",
                    "type": TrainComponent,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
