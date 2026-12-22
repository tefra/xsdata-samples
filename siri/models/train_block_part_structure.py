from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.train_part_ref_structure import TrainPartRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TrainBlockPartStructure:
    """
    Type for BLOCK part elements of VEHICLE JOURNEY.

    :ivar number_of_block_parts: Total number of BLOCK parts making up
        the train of which this is part.
    :ivar train_part_ref: Reference to a train BLOCK part.
    :ivar position_of_train_block_part: Description of position of train
        BLOCK part within Train to guide passengers where to find it.
        E.g. 'Front four coaches'.
    """

    number_of_block_parts: int = field(
        metadata={
            "name": "NumberOfBlockParts",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    train_part_ref: TrainPartRefStructure = field(
        metadata={
            "name": "TrainPartRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    position_of_train_block_part: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "PositionOfTrainBlockPart",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
