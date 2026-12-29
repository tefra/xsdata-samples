from __future__ import annotations

from dataclasses import dataclass

from .powered_train_ref_structure import PoweredTrainRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PoweredTrainRef(PoweredTrainRefStructure):
    """
    Reference to a POWERED TRAIN. v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
