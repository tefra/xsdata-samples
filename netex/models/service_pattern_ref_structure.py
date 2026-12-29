from __future__ import annotations

from dataclasses import dataclass, field

from .journey_pattern_ref_structure import JourneyPatternRefStructure
from .name_of_class_service_pattern_ref_structure_type import (
    NameOfClassServicePatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServicePatternRefStructure(JourneyPatternRefStructure):
    """
    Type for a reference to a SERVICE PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServicePatternRefStructure
    """

    name_of_ref_class: NameOfClassServicePatternRefStructureType = field(
        default=NameOfClassServicePatternRefStructureType.SERVICE_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
