from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_data_source_ref_structure_type import (
    NameOfClassDataSourceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DataSourceRefStructure(VersionOfObjectRefStructure):
    """
    Type for a Reference to a DATA SOURCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DataSourceRefStructure
    """

    name_of_ref_class: NameOfClassDataSourceRefStructureType = field(
        default=NameOfClassDataSourceRefStructureType.DATA_SOURCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
