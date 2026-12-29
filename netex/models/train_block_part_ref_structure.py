from __future__ import annotations

from dataclasses import dataclass, field

from .block_part_ref_structure import BlockPartRefStructure
from .name_of_class_train_block_part_ref_structure_type import (
    NameOfClassTrainBlockPartRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainBlockPartRefStructure(BlockPartRefStructure):
    """
    Type for a reference to a TRAIN BLOCK PART.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrainBlockPartRefStructure
    """

    name_of_ref_class: NameOfClassTrainBlockPartRefStructureType = field(
        default=NameOfClassTrainBlockPartRefStructureType.TRAIN_BLOCK_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
