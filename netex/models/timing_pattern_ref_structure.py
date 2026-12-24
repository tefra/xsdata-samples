from __future__ import annotations

from dataclasses import dataclass, field

from .link_sequence_ref_structure import LinkSequenceRefStructure
from .name_of_class_timing_pattern_ref_structure_type import (
    NameOfClassTimingPatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingPatternRefStructure(LinkSequenceRefStructure):
    name_of_ref_class: NameOfClassTimingPatternRefStructureType = field(
        default=NameOfClassTimingPatternRefStructureType.TIMING_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
