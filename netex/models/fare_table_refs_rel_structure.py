from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .fare_table_ref import FareTableRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .standard_fare_table_ref import StandardFareTableRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareTableRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to FARE FARE TABLEs.
    """

    class Meta:
        name = "fareTableRefs_RelStructure"

    fare_table_ref: Sequence[StandardFareTableRef | FareTableRef] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "StandardFareTableRef",
                    "type": StandardFareTableRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FareTableRef",
                    "type": FareTableRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
