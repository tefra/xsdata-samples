from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class HardShoulderRunningRestriction(TypeOfRegulation):
    clear_hard_shoulder: bool | None = field(
        default=None,
        metadata={
            "name": "clearHardShoulder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    hard_shoulder_running_active: bool | None = field(
        default=None,
        metadata={
            "name": "hardShoulderRunningActive",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    hard_shoulder_running_restriction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_hardShoulderRunningRestrictionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
