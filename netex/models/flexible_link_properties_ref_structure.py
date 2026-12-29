from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_flexible_link_properties_ref_structure_type import (
    NameOfClassFlexibleLinkPropertiesRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleLinkPropertiesRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a FLEXIBLE LINK PROPERTies.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FlexibleLinkPropertiesRefStructure
    """

    name_of_ref_class: NameOfClassFlexibleLinkPropertiesRefStructureType = field(
        default=NameOfClassFlexibleLinkPropertiesRefStructureType.FLEXIBLE_LINK_PROPERTIES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
