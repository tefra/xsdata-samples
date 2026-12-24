from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activity import Activity
from datexii.models.disturbance_activity_type_enum_2 import (
    DisturbanceActivityTypeEnum2,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class DisturbanceActivity(Activity):
    disturbance_activity_type: DisturbanceActivityTypeEnum2 = field(
        metadata={
            "name": "disturbanceActivityType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    disturbance_activity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_disturbanceActivityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
