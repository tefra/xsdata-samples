from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cdirection_enum_1 import AlertCDirectionEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCDirectionEnum2:
    class Meta:
        name = "_AlertCDirectionEnum"

    value: AlertCDirectionEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
