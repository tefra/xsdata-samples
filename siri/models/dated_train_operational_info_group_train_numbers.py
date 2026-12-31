from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.train_number_ref_structure import TrainNumberRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DatedTrainOperationalInfoGroupTrainNumbers:
    """
    :ivar train_number_ref: TRAIN NUMBER assigned to VEHICLE JOURNEY.
        +SIRI 2.0
    """

    class Meta:
        global_type = False

    train_number_ref: list[TrainNumberRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "TrainNumberRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
