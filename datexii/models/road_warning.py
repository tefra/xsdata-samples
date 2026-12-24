from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.road_warning_type_enum_2 import RoadWarningTypeEnum2
from datexii.models.warning import Warning

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class RoadWarning(Warning):
    road_warning_type: RoadWarningTypeEnum2 = field(
        metadata={
            "name": "roadWarningType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    road_warning_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadWarningExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
