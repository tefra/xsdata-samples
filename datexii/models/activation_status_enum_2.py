from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_status_enum_1 import ActivationStatusEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ActivationStatusEnum2:
    class Meta:
        name = "_ActivationStatusEnum"

    value: ActivationStatusEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
