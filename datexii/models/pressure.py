from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.pressure_value import PressureValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Pressure:
    pressure_value: PressureValue = field(
        metadata={
            "name": "pressureValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    pressure_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pressureExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
