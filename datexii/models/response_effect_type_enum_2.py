from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.response_effect_type_enum_1 import ResponseEffectTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ResponseEffectTypeEnum2:
    class Meta:
        name = "_ResponseEffectTypeEnum"

    value: ResponseEffectTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
