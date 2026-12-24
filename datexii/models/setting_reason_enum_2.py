from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.setting_reason_enum_1 import SettingReasonEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SettingReasonEnum2:
    class Meta:
        name = "_SettingReasonEnum"

    value: SettingReasonEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
