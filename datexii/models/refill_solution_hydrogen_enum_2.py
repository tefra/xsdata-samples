from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.refill_solution_hydrogen_enum_1 import (
    RefillSolutionHydrogenEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class RefillSolutionHydrogenEnum2:
    class Meta:
        name = "_RefillSolutionHydrogenEnum"

    value: RefillSolutionHydrogenEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
