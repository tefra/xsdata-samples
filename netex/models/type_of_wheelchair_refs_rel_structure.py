from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .type_of_wheelchair_ref import TypeOfWheelchairRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfWheelchairRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of TYPEs OF WHEELCHAIR.
    """

    class Meta:
        name = "typeOfWheelchairRefs_RelStructure"

    type_of_wheelchair_ref: Sequence[TypeOfWheelchairRef] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfWheelchairRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
