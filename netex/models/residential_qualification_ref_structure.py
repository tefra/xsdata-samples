from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_residential_qualification_ref_structure_type import (
    NameOfClassResidentialQualificationRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResidentialQualificationRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassResidentialQualificationRefStructureType = field(
        default=NameOfClassResidentialQualificationRefStructureType.RESIDENTIAL_QUALIFICATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
