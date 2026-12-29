from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .access_zone import AccessZone
from .access_zone_ref import AccessZoneRef
from .containment_aggregation_structure import ContainmentAggregationStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessZonesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of ACCESS ZONEs.
    """

    class Meta:
        name = "accessZones_RelStructure"

    access_zone_ref_or_access_zone: Sequence[AccessZoneRef | AccessZone] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AccessZoneRef",
                        "type": AccessZoneRef,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                    {
                        "name": "AccessZone",
                        "type": AccessZone,
                        "namespace": "http://www.netex.org.uk/netex",
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
