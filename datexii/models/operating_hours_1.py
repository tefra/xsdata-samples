from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.closure_information_1 import ClosureInformation1
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OperatingHours1:
    class Meta:
        name = "OperatingHours"

    closure_information: ClosureInformation1 | None = field(
        default=None,
        metadata={
            "name": "closureInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operating_hours_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingHoursExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
