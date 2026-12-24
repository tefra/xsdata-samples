from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.measurement_specific_characteristics import (
    MeasurementSpecificCharacteristics,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementSiteIndexMeasurementSpecificCharacteristics:
    class Meta:
        name = "_MeasurementSiteIndexMeasurementSpecificCharacteristics"

    measurement_specific_characteristics: MeasurementSpecificCharacteristics = field(
        metadata={
            "name": "measurementSpecificCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    index: int = field(
        metadata={
            "type": "Attribute",
        }
    )
