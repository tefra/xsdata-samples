from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.relative_position_on_carriageway_enum_1 import (
    RelativePositionOnCarriagewayEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class RelativePositionOnCarriagewayEnum2:
    class Meta:
        name = "_RelativePositionOnCarriagewayEnum"

    value: RelativePositionOnCarriagewayEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
