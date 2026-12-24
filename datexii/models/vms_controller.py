from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.vms_controller_vms_index_vms import (
    VmsControllerVmsIndexVms,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsController:
    number_of_vms: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVms",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    external_identifier: str | None = field(
        default=None,
        metadata={
            "name": "externalIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    ip_address: str | None = field(
        default=None,
        metadata={
            "name": "ipAddress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    electronic_address: str | None = field(
        default=None,
        metadata={
            "name": "electronicAddress",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    vms: list[VmsControllerVmsIndexVms] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_controller_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsControllerExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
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
