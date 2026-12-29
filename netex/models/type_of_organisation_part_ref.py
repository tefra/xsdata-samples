from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_organisation_part_ref_structure_type import (
    NameOfClassTypeOfOrganisationPartRefStructureType,
)
from .type_of_organisation_part_ref_structure import (
    TypeOfOrganisationPartRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOrganisationPartRef(TypeOfOrganisationPartRefStructure):
    """
    Reference to a TYPE OF ORGANISATION PART.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    name_of_ref_class: (
        NameOfClassTypeOfOrganisationPartRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
