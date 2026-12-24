from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_table_reference import DeviceTableReference
from datexii.models.extension_type import ExtensionType
from datexii.models.measurement_site_table_versioned_reference_2 import (
    MeasurementSiteTableVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class MeasurementSiteTableReference(DeviceTableReference):
    measurement_site_table_reference: MeasurementSiteTableVersionedReference2 = field(
        metadata={
            "name": "measurementSiteTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    measurement_site_table_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measurementSiteTableReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
