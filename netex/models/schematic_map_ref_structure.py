from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_schematic_map_ref_structure_type import (
    NameOfClassSchematicMapRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SchematicMapRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassSchematicMapRefStructureType = field(
        default=NameOfClassSchematicMapRefStructureType.SCHEMATIC_MAP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
