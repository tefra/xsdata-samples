from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tmplan_implementing_action import TmplanImplementingAction

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class OperatorActionExtendedTmplan:
    tmplan_implementing_action: TmplanImplementingAction | None = field(
        default=None,
        metadata={
            "name": "tmplanImplementingAction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
