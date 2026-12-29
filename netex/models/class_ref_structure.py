from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassRefStructure:
    """
    Type for a reference to the Class of a ENTITY.

    Attributes:
        value:
        name_of_class: Name of referenced Class.
    """

    value: str = field()
    name_of_class: NameOfClass = field(
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        }
    )
