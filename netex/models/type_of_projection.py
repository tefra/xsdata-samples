from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_projection_value_structure import TypeOfProjectionValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProjection(TypeOfProjectionValueStructure):
    """
    Classification of a PROJECTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
