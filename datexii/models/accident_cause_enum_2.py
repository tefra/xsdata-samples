from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.accident_cause_enum_1 import AccidentCauseEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AccidentCauseEnum2:
    class Meta:
        name = "_AccidentCauseEnum"

    value: AccidentCauseEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
