from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.conditions import Conditions
from datexii.models.extension_type import ExtensionType
from datexii.models.humidity import Humidity
from datexii.models.pollution import Pollution
from datexii.models.poor_environment_type_enum_2 import (
    PoorEnvironmentTypeEnum2,
)
from datexii.models.precipitation_detail import PrecipitationDetail
from datexii.models.pressure import Pressure
from datexii.models.temperature import Temperature
from datexii.models.visibility import Visibility
from datexii.models.wind import Wind

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class PoorEnvironmentConditions(Conditions):
    poor_environment_type: list[PoorEnvironmentTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "poorEnvironmentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    precipitation_detail: PrecipitationDetail | None = field(
        default=None,
        metadata={
            "name": "precipitationDetail",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    visibility: Visibility | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    pollution: Pollution | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    temperature: Temperature | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    wind: Wind | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    humidity: Humidity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    pressure: Pressure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    poor_environment_conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_poorEnvironmentConditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
