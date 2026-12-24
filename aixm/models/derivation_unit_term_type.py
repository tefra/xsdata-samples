from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.unit_of_measure_type import UnitOfMeasureType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DerivationUnitTermType(UnitOfMeasureType):
    exponent: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
