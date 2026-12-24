from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measurement_or_calculation_time import (
    MeasurementOrCalculationTime,
)
from datexii.models.measurement_site_versioned_reference_1 import (
    MeasurementSiteVersionedReference1,
)
from datexii.models.site_measurements_index_physical_quantity import (
    SiteMeasurementsIndexPhysicalQuantity,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class SiteMeasurements:
    measurement_site_reference: MeasurementSiteVersionedReference1 = field(
        metadata={
            "name": "measurementSiteReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    physical_quantity: list[SiteMeasurementsIndexPhysicalQuantity] = field(
        default_factory=list,
        metadata={
            "name": "physicalQuantity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_time_default: MeasurementOrCalculationTime = field(
        metadata={
            "name": "measurementTimeDefault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    site_measurements_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_siteMeasurementsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
