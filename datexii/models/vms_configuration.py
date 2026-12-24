from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.vms_configuration_display_area_index_display_area import (
    VmsConfigurationDisplayAreaIndexDisplayArea,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsConfiguration:
    number_of_display_areas: int | None = field(
        default=None,
        metadata={
            "name": "numberOfDisplayAreas",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_area: list[VmsConfigurationDisplayAreaIndexDisplayArea] = field(
        default_factory=list,
        metadata={
            "name": "displayArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_configuration_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsConfigurationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
