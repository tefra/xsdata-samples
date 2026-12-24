from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.thresholds import Thresholds

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AvailableSpacesThresholds(Thresholds):
    available_spaces_thresholds_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_availableSpacesThresholdsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
