from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RelationshipStructure:
    """
    Abstract Type for a serialisation of a NeTEx relationship.

    Attributes:
        id: Identifier of the relationship.
    """

    class Meta:
        name = "relationshipStructure"

    id: NameOfClass | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
