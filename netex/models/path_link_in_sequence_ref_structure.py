from __future__ import annotations

from dataclasses import dataclass, field

from .link_in_sequence_ref_structure import LinkInSequenceRefStructure
from .name_of_class_path_link_in_sequence_ref_structure_type import (
    NameOfClassPathLinkInSequenceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinkInSequenceRefStructure(LinkInSequenceRefStructure):
    """
    Type for Reference to a PATH LINK IN SEQUENCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PathLinkInSequenceRefStructure
    """

    name_of_ref_class: NameOfClassPathLinkInSequenceRefStructureType = field(
        default=NameOfClassPathLinkInSequenceRefStructureType.PATH_LINK_IN_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
