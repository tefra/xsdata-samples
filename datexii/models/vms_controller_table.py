from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.vms_controller import VmsController

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsControllerTable:
    vms_controller_table_identification: str | None = field(
        default=None,
        metadata={
            "name": "vmsControllerTableIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    vms_controller: list[VmsController] = field(
        default_factory=list,
        metadata={
            "name": "vmsController",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "min_occurs": 1,
        },
    )
    vms_controller_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsControllerTableExtension",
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
