from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.conditions import Conditions
from siri.models.extension_type import ExtensionType
from siri.models.humidity import Humidity
from siri.models.pollution_measurement import PollutionMeasurement
from siri.models.poor_environment_type_enum import PoorEnvironmentTypeEnum
from siri.models.precipitation_detail import PrecipitationDetail
from siri.models.temperature import Temperature
from siri.models.visibility import Visibility
from siri.models.wind import Wind

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class PoorEnvironmentConditions(Conditions):
    poor_environment_type: list[PoorEnvironmentTypeEnum] = field(
        default_factory=list,
        metadata={
            "name": "poorEnvironmentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "min_occurs": 1,
        },
    )
    precipitation_detail: PrecipitationDetail | None = field(
        default=None,
        metadata={
            "name": "precipitationDetail",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    visibility: Visibility | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    pollution_measurement: list[PollutionMeasurement] = field(
        default_factory=list,
        metadata={
            "name": "pollutionMeasurement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    temperature: Temperature | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    wind: Wind | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    humidity: Humidity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    poor_environment_conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "poorEnvironmentConditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
