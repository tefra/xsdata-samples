from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.numercial_speed_value import NumercialSpeedValue

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class CompulsoryMinSpeed(NumercialSpeedValue):
    compulsory_min_speed_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_compulsoryMinSpeedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
