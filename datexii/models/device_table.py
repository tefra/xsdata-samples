from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device import Device
from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DeviceTable:
    device_table_name: str | None = field(
        default=None,
        metadata={
            "name": "deviceTableName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    accountable_authority: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "accountableAuthority",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    device: list[Device] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "min_occurs": 1,
        },
    )
    device_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_deviceTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
