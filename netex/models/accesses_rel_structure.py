from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access import Access
from .access_ref import AccessRef
from .containment_aggregation_structure import ContainmentAggregationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of ACCESS Links.
    """

    class Meta:
        name = "accesses_RelStructure"

    access_ref_or_access: Sequence[AccessRef | Access] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AccessRef",
                    "type": AccessRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Access",
                    "type": Access,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
