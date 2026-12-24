from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_other_organisation_ref_structure_type import (
    NameOfClassOtherOrganisationRefStructureType,
)
from .organisation_ref_structure import OrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherOrganisationRefStructure(OrganisationRefStructure):
    name_of_ref_class: NameOfClassOtherOrganisationRefStructureType = field(
        default=NameOfClassOtherOrganisationRefStructureType.OTHER_ORGANISATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
