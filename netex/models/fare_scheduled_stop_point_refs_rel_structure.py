from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .fare_scheduled_stop_point_ref import FareScheduledStopPointRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareScheduledStopPointRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of FARE SCHEDULED STOP POINTs.
    """

    class Meta:
        name = "fareScheduledStopPointRefs_RelStructure"

    fare_scheduled_stop_point_ref: Sequence[FareScheduledStopPointRef] = field(
        default_factory=list,
        metadata={
            "name": "FareScheduledStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
