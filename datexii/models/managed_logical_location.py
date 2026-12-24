from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class ManagedLogicalLocation:
    managed_logical_location: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "managedLogicalLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    distance_from_logical_location: int | None = field(
        default=None,
        metadata={
            "name": "distanceFromLogicalLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    managed_location: Location | None = field(
        default=None,
        metadata={
            "name": "managedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    managed_logical_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_managedLogicalLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
