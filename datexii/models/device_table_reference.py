from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.global_reference import GlobalReference

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class DeviceTableReference(GlobalReference):
    device_table_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_deviceTableReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
