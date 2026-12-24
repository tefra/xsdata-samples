from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_layer_ref_structure_type import (
    NameOfClassLayerRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LayerRefStructure(GroupOfEntitiesRefStructure):
    name_of_ref_class: NameOfClassLayerRefStructureType = field(
        default=NameOfClassLayerRefStructureType.LAYER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
