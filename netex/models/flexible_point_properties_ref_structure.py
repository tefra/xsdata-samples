from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_flexible_point_properties_ref_structure_type import (
    NameOfClassFlexiblePointPropertiesRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexiblePointPropertiesRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassFlexiblePointPropertiesRefStructureType = field(
        default=NameOfClassFlexiblePointPropertiesRefStructureType.FLEXIBLE_POINT_PROPERTIES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
