from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.train import Train

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyFormationGroupTrains:
    class Meta:
        global_type = False

    train_ref_or_train: list[object | Train] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainRef",
                    "type": object,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Train",
                    "type": Train,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
