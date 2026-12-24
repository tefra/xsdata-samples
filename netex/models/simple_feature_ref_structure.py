from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_points_ref_structure import GroupOfPointsRefStructure
from .name_of_class_simple_feature_ref_structure_type import (
    NameOfClassSimpleFeatureRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SimpleFeatureRefStructure(GroupOfPointsRefStructure):
    name_of_ref_class: NameOfClassSimpleFeatureRefStructureType = field(
        default=NameOfClassSimpleFeatureRefStructureType.SIMPLE_FEATURE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
