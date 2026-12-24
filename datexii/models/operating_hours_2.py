from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.closure_information_2 import ClosureInformation2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OperatingHours2:
    class Meta:
        name = "OperatingHours"

    closure_information: ClosureInformation2 | None = field(
        default=None,
        metadata={
            "name": "closureInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operating_hours_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
