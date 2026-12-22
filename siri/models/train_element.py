from __future__ import annotations

from dataclasses import dataclass

from siri.models.train_element_structure import TrainElementStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainElement(TrainElementStructure):
    """
    An elementary component of a TRAIN, e.g. wagon or locomotive. (since
    SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
