from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_organisation_part_ref_structure_type import (
    NameOfClassTypeOfOrganisationPartRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOrganisationPartRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to an ORGANISATION PART.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfOrganisationPartRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfOrganisationPartRefStructureType = field(
        default=NameOfClassTypeOfOrganisationPartRefStructureType.TYPE_OF_ORGANISATION_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
