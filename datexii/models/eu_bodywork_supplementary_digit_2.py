from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eu_bodywork_supplementary_digit_1 import (
    EuBodyworkSupplementaryDigit1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class EuBodyworkSupplementaryDigit2:
    class Meta:
        name = "_EuBodyworkSupplementaryDigit"

    value: EuBodyworkSupplementaryDigit1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
