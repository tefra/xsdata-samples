from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dedicated_usage_enum_2 import DedicatedUsageEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.location import Location
from datexii.models.managed_logical_location import ManagedLogicalLocation
from datexii.models.multilingual_string import MultilingualString
from datexii.models.physical_support_enum_2 import PhysicalSupportEnum2
from datexii.models.url_link import UrlLink
from datexii.models.vms_configuration import VmsConfiguration
from datexii.models.vms_type_enum_2 import VmsTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class Vms:
    lanterns_present: bool | None = field(
        default=None,
        metadata={
            "name": "lanternsPresent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    owner: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    physical_support: PhysicalSupportEnum2 | None = field(
        default=None,
        metadata={
            "name": "physicalSupport",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_type: VmsTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "vmsType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_type_code: str | None = field(
        default=None,
        metadata={
            "name": "vmsTypeCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    dynamically_configurable: bool | None = field(
        default=None,
        metadata={
            "name": "dynamicallyConfigurable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_height: float | None = field(
        default=None,
        metadata={
            "name": "displayHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_width: float | None = field(
        default=None,
        metadata={
            "name": "displayWidth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    height_above_carriageway: float | None = field(
        default=None,
        metadata={
            "name": "heightAboveCarriageway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    dedicated_usage: DedicatedUsageEnum2 | None = field(
        default=None,
        metadata={
            "name": "dedicatedUsage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_configuration: VmsConfiguration = field(
        metadata={
            "name": "vmsConfiguration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    vms_location: Location | None = field(
        default=None,
        metadata={
            "name": "vmsLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    managed_logical_location: ManagedLogicalLocation | None = field(
        default=None,
        metadata={
            "name": "managedLogicalLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    image_link: UrlLink | None = field(
        default=None,
        metadata={
            "name": "imageLink",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
