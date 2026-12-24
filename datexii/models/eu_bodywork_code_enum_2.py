from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eu_bodywork_code_enum_1 import EuBodyworkCodeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EuBodyworkCodeEnum2:
    class Meta:
        name = "_EuBodyworkCodeEnum"

    value: EuBodyworkCodeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
