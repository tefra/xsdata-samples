from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eu_bodywork_code_enum_2 import EuBodyworkCodeEnum2
from datexii.models.eu_bodywork_supplementary_digit_2 import (
    EuBodyworkSupplementaryDigit2,
)
from datexii.models.eu_special_purpose_vehicle_enum_2 import (
    EuSpecialPurposeVehicleEnum2,
)
from datexii.models.eu_vehicle_category_enum_2 import EuVehicleCategoryEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class RegulatedCharacteristics:
    eu_vehicle_category: list[EuVehicleCategoryEnum2] = field(
        default_factory=list,
        metadata={
            "name": "euVehicleCategory",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    eu_special_purpose_vehicle: EuSpecialPurposeVehicleEnum2 | None = field(
        default=None,
        metadata={
            "name": "euSpecialPurposeVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    national_special_purpose_vehicle: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "nationalSpecialPurposeVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    offroad_vehicle: bool | None = field(
        default=None,
        metadata={
            "name": "offroadVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    special_purpose_vehicle: bool | None = field(
        default=None,
        metadata={
            "name": "specialPurposeVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    eu_bodywork_code: EuBodyworkCodeEnum2 | None = field(
        default=None,
        metadata={
            "name": "euBodyworkCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    eu_bodywork_supplementary_digit: EuBodyworkSupplementaryDigit2 | None = (
        field(
            default=None,
            metadata={
                "name": "euBodyworkSupplementaryDigit",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/commonExtension",
            },
        )
    )
    regulated_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_regulatedCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
