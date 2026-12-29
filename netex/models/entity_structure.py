from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntityStructure:
    """
    Type for ENTITY.

    Attributes:
        name_of_class_attribute: Name of Class of the ENTITY. Allows
            reflection. Fixed for each ENTITY type.
        id: Identifier of ENTITY.
    """

    name_of_class_attribute: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
