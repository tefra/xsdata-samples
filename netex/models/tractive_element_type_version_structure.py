from __future__ import annotations

from dataclasses import dataclass

from .train_element_type_version_structure import (
    TrainElementTypeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveElementTypeVersionStructure(TrainElementTypeVersionStructure):
    """
    Type for a TRAIN ELEMENT.
    """

    class Meta:
        name = "TractiveElementType_VersionStructure"
