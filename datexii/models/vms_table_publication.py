from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.vms_controller_table import VmsControllerTable

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsTablePublication(PayloadPublication):
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    vms_controller_table: list[VmsControllerTable] = field(
        default_factory=list,
        metadata={
            "name": "vmsControllerTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "min_occurs": 1,
        },
    )
    vms_table_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vmsTablePublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
