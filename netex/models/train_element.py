from __future__ import annotations

from dataclasses import dataclass, field

from .train_element_type_version_structure import (
    TrainElementTypeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainElement(TrainElementTypeVersionStructure):
    """
    According to Transmodel v6.2, this should really be called TRAIN
    ELEMENT TYPE and be abstract .

    Use as concrete element DEPRECATED. Instead, use more specific TRAILING
    ELEMENT TYPE or TRACTIVE ELEMENT TYPE subtypes. Note: should be renamed
    and removed in v3.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
