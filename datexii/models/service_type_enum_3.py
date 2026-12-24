from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.service_type_enum_1 import ServiceTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ServiceTypeEnum3:
    class Meta:
        name = "_ServiceTypeEnum"

    value: ServiceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
