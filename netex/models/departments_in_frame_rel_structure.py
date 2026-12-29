from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .department import Department

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DepartmentsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of DEPARTMENTs.
    """

    class Meta:
        name = "departmentsInFrame_RelStructure"

    department: Sequence[Department] = field(
        default_factory=list,
        metadata={
            "name": "Department",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
