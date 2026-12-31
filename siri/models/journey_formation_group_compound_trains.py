from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.compound_train import CompoundTrain

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyFormationGroupCompoundTrains:
    class Meta:
        global_type = False

    compound_train_ref_or_compound_train: list[object | CompoundTrain] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CompoundTrainRef",
                    "type": object,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "CompoundTrain",
                    "type": CompoundTrain,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
