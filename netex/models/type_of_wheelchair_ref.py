from __future__ import annotations

from dataclasses import dataclass

from .type_of_wheelchair_ref_structure import TypeOfWheelchairRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfWheelchairRef(TypeOfWheelchairRefStructure):
    """
    Reference to a TYPE OF WHEELCHAIR. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
