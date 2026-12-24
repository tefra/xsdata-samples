from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.device_reference import DeviceReference
from datexii.models.extension_type import ExtensionType
from datexii.models.measurement_site_versioned_reference_3 import (
    MeasurementSiteVersionedReference3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class MeasurementSiteReference(DeviceReference):
    measurement_site_reference: MeasurementSiteVersionedReference3 = field(
        metadata={
            "name": "measurementSiteReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        }
    )
    measurement_site_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measurementSiteReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
