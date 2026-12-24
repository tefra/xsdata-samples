from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.altitude_accuracy_enum_1 import AltitudeAccuracyEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AltitudeAccuracyEnum2:
    class Meta:
        name = "_AltitudeAccuracyEnum"

    value: AltitudeAccuracyEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
