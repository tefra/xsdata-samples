from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_line_value_structure import TypeOfLineValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLine(TypeOfLineValueStructure):
    """
    A classification of a LINE according to its functional purpose. +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
