from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_1 import OperatingHours1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessAndEgress:
    exit_possible_at_any_time: bool | None = field(
        default=None,
        metadata={
            "name": "exitPossibleAtAnyTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    open_time: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "openTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    entrance_open_time: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "entranceOpenTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    exit_open_time: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "exitOpenTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_and_egress_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessAndEgressExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
