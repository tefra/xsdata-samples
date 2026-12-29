from __future__ import annotations

from dataclasses import dataclass

from .unpowered_train_ref_structure import UnpoweredTrainRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UnpoweredTrainRef(UnpoweredTrainRefStructure):
    """
    Reference to a UNPOWERED TRAIN. v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
