from __future__ import annotations

from dataclasses import dataclass

from .train_element_type_ref_structure import TrainElementTypeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainElementRef(TrainElementTypeRefStructure):
    """
    DEPRECATED: renamed to TRAIN ELEMENT TYPE. -v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
