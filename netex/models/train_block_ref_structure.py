from __future__ import annotations

from dataclasses import dataclass, field

from .block_ref_structure import BlockRefStructure
from .name_of_class_train_block_ref_structure_type import (
    NameOfClassTrainBlockRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainBlockRefStructure(BlockRefStructure):
    name_of_ref_class: NameOfClassTrainBlockRefStructureType = field(
        default=NameOfClassTrainBlockRefStructureType.TRAIN_BLOCK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
