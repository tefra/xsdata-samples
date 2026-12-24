from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_2 import OperatingHours2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class UnknownOperatingHours2(OperatingHours2):
    class Meta:
        name = "UnknownOperatingHours"

    unknown_operating_hours_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_unknownOperatingHoursExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
