from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.house_number_side_enum_2 import HouseNumberSideEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class SupplementaryPositionalDescriptionExtended:
    house_number_side: HouseNumberSideEnum2 | None = field(
        default=None,
        metadata={
            "name": "houseNumberSide",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        },
    )
