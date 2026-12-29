from __future__ import annotations

from dataclasses import dataclass

from .train_version_structure import TrainVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UnpoweredTrainVersionStructure(TrainVersionStructure):
    """
    Type for a UNPOWERED TRAIN.
    """

    class Meta:
        name = "UnpoweredTrain_VersionStructure"
