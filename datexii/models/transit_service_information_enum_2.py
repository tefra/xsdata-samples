from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.transit_service_information_enum_1 import (
    TransitServiceInformationEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TransitServiceInformationEnum2:
    class Meta:
        name = "_TransitServiceInformationEnum"

    value: TransitServiceInformationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
