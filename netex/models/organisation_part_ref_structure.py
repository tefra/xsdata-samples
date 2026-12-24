from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_organisation_part_ref_structure_type import (
    NameOfClassOrganisationPartRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OrganisationPartRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassOrganisationPartRefStructureType = field(
        default=NameOfClassOrganisationPartRefStructureType.ORGANISATION_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
