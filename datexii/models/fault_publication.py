from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.all_faults_of_single_device import AllFaultsOfSingleDevice
from datexii.models.extension_type import ExtensionType
from datexii.models.faults_of_all_devices_from_table import (
    FaultsOfAllDevicesFromTable,
)
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class FaultPublication(PayloadPublication):
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    all_faults_of_single_device: list[AllFaultsOfSingleDevice] = field(
        default_factory=list,
        metadata={
            "name": "allFaultsOfSingleDevice",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    faults_of_all_devices_from_table: list[FaultsOfAllDevicesFromTable] = (
        field(
            default_factory=list,
            metadata={
                "name": "faultsOfAllDevicesFromTable",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            },
        )
    )
    fault_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_faultPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
