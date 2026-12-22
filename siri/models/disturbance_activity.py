from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.activity import Activity
from siri.models.disturbance_activity_type_enum import (
    DisturbanceActivityTypeEnum,
)
from siri.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class DisturbanceActivity(Activity):
    disturbance_activity_type: DisturbanceActivityTypeEnum = field(
        metadata={
            "name": "disturbanceActivityType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    disturbance_activity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "disturbanceActivityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
