from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class NumberPlateCharacteristics:
    country_of_registration: str | None = field(
        default=None,
        metadata={
            "name": "countryOfRegistration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
            "max_length": 2,
        },
    )
    start_of_numeric_code: int | None = field(
        default=None,
        metadata={
            "name": "startOfNumericCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    number_plate_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_numberPlateCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
