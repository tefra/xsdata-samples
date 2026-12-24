from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_data_source_ref_structure_type import (
    NameOfClassDataSourceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataSourceRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassDataSourceRefStructureType = field(
        default=NameOfClassDataSourceRefStructureType.DATA_SOURCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
