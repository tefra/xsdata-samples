from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .responsibility_role import ResponsibilityRole
from .responsibility_role_ref import ResponsibilityRoleRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilityRolesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of RESPONSIBILITY ROLEs.
    """

    class Meta:
        name = "ResponsibilityRoles_RelStructure"

    responsibility_role_ref_or_responsibility_role: Sequence[
        ResponsibilityRoleRef | ResponsibilityRole
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ResponsibilityRoleRef",
                    "type": ResponsibilityRoleRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ResponsibilityRole",
                    "type": ResponsibilityRole,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
