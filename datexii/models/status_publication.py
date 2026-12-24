from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.status import Status
from datexii.models.status_of_all_devices_from_table import (
    StatusOfAllDevicesFromTable,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class StatusPublication(PayloadPublication):
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    status: list[Status] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    status_of_all_devices_from_table: list[StatusOfAllDevicesFromTable] = (
        field(
            default_factory=list,
            metadata={
                "name": "statusOfAllDevicesFromTable",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            },
        )
    )
    status_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_statusPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
