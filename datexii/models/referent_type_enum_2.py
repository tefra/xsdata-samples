from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.referent_type_enum_1 import ReferentTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class ReferentTypeEnum2:
    class Meta:
        name = "_ReferentTypeEnum"

    value: ReferentTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
