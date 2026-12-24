from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.driver_characteristics_type_enum_2 import (
    DriverCharacteristicsTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.licence_characteristics_enum_2 import (
    LicenceCharacteristicsEnum2,
)
from datexii.models.non_negative_integer_comparison import (
    NonNegativeIntegerComparison,
)
from datexii.models.time_drivers_licence_held import TimeDriversLicenceHeld

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class DriverCondition(Condition1):
    driver_characteristics_type: DriverCharacteristicsTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "driverCharacteristicsType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    licence_characteristics: LicenceCharacteristicsEnum2 | None = field(
        default=None,
        metadata={
            "name": "licenceCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    age_of_driver: NonNegativeIntegerComparison | None = field(
        default=None,
        metadata={
            "name": "ageOfDriver",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    time_drivers_licence_held: TimeDriversLicenceHeld | None = field(
        default=None,
        metadata={
            "name": "timeDriversLicenceHeld",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    driver_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_driverConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
