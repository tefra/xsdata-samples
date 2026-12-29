from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .service_link import ServiceLink

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceLinksInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of SERVICE LINKs.
    """

    class Meta:
        name = "serviceLinksInFrame_RelStructure"

    service_link: Sequence[ServiceLink] = field(
        default_factory=list,
        metadata={
            "name": "ServiceLink",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
