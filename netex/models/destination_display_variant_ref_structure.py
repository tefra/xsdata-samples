from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_destination_display_variant_ref_structure_type import (
    NameOfClassDestinationDisplayVariantRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DestinationDisplayVariantRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DESTINATION DISPLAY VARIANT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DestinationDisplayVariantRefStructure
    """

    name_of_ref_class: NameOfClassDestinationDisplayVariantRefStructureType = field(
        default=NameOfClassDestinationDisplayVariantRefStructureType.DESTINATION_DISPLAY_VARIANT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
