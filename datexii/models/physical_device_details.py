from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class PhysicalDeviceDetails:
    barcode: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    installation_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "installationDate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    manufacture_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "manufactureDate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
    manufacturer: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    model: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    serial_number: str | None = field(
        default=None,
        metadata={
            "name": "serialNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    stock_code: str | None = field(
        default=None,
        metadata={
            "name": "stockCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        },
    )
    physical_device_details_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_physicalDeviceDetailsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
