from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_validity_value_structure import TypeOfValidityValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfValidity(TypeOfValidityValueStructure):
    """
    A classification of the validity of TYPEs OF FRAME.

    E.g. frames for schedules designed for DAY TYPEs, for specific
    OPERATING DAYs.

    Attributes:
        id: Reference to a TYPE OF VALIDITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
