from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.poor_environment_type_enum_1 import (
    PoorEnvironmentTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class PoorEnvironmentTypeEnum2:
    class Meta:
        name = "_PoorEnvironmentTypeEnum"

    value: PoorEnvironmentTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
