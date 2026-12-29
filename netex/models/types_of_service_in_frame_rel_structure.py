from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .type_of_service import TypeOfService

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypesOfServiceInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of TYPE OF SERVICE.
    """

    class Meta:
        name = "typesOfServiceInFrame_RelStructure"

    type_of_service: Sequence[TypeOfService] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfService",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
