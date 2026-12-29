from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfEntityVersionStructure(TypeOfValueVersionStructure):
    """
    Type for a TYPE OF ENTITY.

    Abstract supertype used to define open classifications of value types.

    Attributes:
        name_of_classified_entity_class: Name of Class of the ENTITY.
            Allows reflection. Fixed for each ENTITY type.
    """

    class Meta:
        name = "TypeOfEntity_VersionStructure"

    name_of_classified_entity_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClassifiedEntityClass",
            "type": "Attribute",
        },
    )
