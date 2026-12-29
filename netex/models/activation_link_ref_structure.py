from __future__ import annotations

from dataclasses import dataclass, field

from .link_ref_structure import LinkRefStructure
from .name_of_class_activation_link_ref_structure_type import (
    NameOfClassActivationLinkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationLinkRefStructure(LinkRefStructure):
    """
    Type for a reference to an ACTIVATION LINK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ActivationLinkRefStructure
    """

    name_of_ref_class: NameOfClassActivationLinkRefStructureType = field(
        default=NameOfClassActivationLinkRefStructureType.ACTIVATION_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
