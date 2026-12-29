from __future__ import annotations

from dataclasses import dataclass, field

from .powered_train_version_structure import PoweredTrainVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PoweredTrain(PoweredTrainVersionStructure):
    """
    A TRAIN that is able to move under its own power. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
