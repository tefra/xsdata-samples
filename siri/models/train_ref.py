from __future__ import annotations

from dataclasses import dataclass

from siri.models.train_ref_structure import TrainRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainRef(TrainRefStructure):
    """
    Reference to a TRAIN. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
