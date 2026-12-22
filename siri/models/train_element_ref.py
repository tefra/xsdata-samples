from __future__ import annotations

from dataclasses import dataclass

from siri.models.train_element_ref_structure import TrainElementRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainElementRef(TrainElementRefStructure):
    """
    Reference to a TRAIN ELEMENT. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
