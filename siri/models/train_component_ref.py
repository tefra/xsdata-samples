from __future__ import annotations

from dataclasses import dataclass

from siri.models.train_component_ref_structure import (
    TrainComponentRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainComponentRef(TrainComponentRefStructure):
    """
    Reference to a TRAIN COMPONENT. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
