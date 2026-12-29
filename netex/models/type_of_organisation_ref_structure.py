from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_organisation_ref_structure_type import (
    NameOfClassTypeOfOrganisationRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOrganisationRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to an ADMINISTRATIVE ZONE.

    Left untyped so as to avoid forwards dependency.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfOrganisationRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfOrganisationRefStructureType = field(
        default=NameOfClassTypeOfOrganisationRefStructureType.TYPE_OF_ORGANISATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
