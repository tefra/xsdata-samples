from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.train_element import TrainElement
from siri.models.train_element_ref import TrainElementRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyFormationGroupTrainElements:
    class Meta:
        global_type = False

    train_element_ref_or_train_element: list[
        TrainElementRef | TrainElement
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainElementRef",
                    "type": TrainElementRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "TrainElement",
                    "type": TrainElement,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
