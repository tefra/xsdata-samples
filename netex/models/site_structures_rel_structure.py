from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .site_structure import SiteStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteStructuresRelStructure(ContainmentAggregationStructure):
    """
    Type for list of SITE STRUCTURES.
    """

    class Meta:
        name = "siteStructures_RelStructure"

    site_structure: Sequence[SiteStructure] = field(
        default_factory=list,
        metadata={
            "name": "SiteStructure",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
