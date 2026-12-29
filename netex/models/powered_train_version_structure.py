from __future__ import annotations

from dataclasses import dataclass

from .train_version_structure import TrainVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PoweredTrainVersionStructure(TrainVersionStructure):
    """
    Type for a POWERED TRAIN.
    """

    class Meta:
        name = "PoweredTrain_VersionStructure"
