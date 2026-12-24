from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_1 import OperatingHours1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class UnknownOperatingHours1(OperatingHours1):
    class Meta:
        name = "UnknownOperatingHours"

    unknown_operating_hours_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_unknownOperatingHoursExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
