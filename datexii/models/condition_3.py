from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class Condition3:
    class Meta:
        name = "Condition"

    negate: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_conditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
