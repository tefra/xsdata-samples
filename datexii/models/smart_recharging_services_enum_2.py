from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.smart_recharging_services_enum_1 import (
    SmartRechargingServicesEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class SmartRechargingServicesEnum2:
    class Meta:
        name = "_SmartRechargingServicesEnum"

    value: SmartRechargingServicesEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
