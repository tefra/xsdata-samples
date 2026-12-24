from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.information_delivery_services_enum_1 import (
    InformationDeliveryServicesEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class InformationDeliveryServicesEnum2:
    class Meta:
        name = "_InformationDeliveryServicesEnum"

    value: InformationDeliveryServicesEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
