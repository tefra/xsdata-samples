from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .responsibility_role_assignment import ResponsibilityRoleAssignment
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilityRoleAssignmentsRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of RESPONSIBILITY ROLE ASSIGNMENTs.
    """

    class Meta:
        name = "responsibilityRoleAssignments_RelStructure"

    responsibility_role_assignment: Sequence[ResponsibilityRoleAssignment] = (
        field(
            default_factory=list,
            metadata={
                "name": "ResponsibilityRoleAssignment",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )
    )
