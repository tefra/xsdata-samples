from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.status_configuration import StatusConfiguration

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ThresholdConfiguration:
    last_maximum_occupancy: int | None = field(
        default=None,
        metadata={
            "name": "lastMaximumOccupancy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    status_configuration: list[StatusConfiguration] = field(
        default_factory=list,
        metadata={
            "name": "statusConfiguration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    threshold_configuration_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_thresholdConfigurationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
