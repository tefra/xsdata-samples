from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.basic_data_value import BasicDataValue
from siri.models.extension_type import ExtensionType
from siri.models.location_characteristics_override import (
    LocationCharacteristicsOverride,
)
from siri.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class MeasuredValue:
    measurement_equipment_type_used: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "measurementEquipmentTypeUsed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    location_characteristics_override: (
        LocationCharacteristicsOverride | None
    ) = field(
        default=None,
        metadata={
            "name": "locationCharacteristicsOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    basic_data_value: BasicDataValue = field(
        metadata={
            "name": "basicDataValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    measured_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "measuredValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
