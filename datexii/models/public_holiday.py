from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.special_day import SpecialDay

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class PublicHoliday(SpecialDay):
    public_holiday_name: MultilingualString = field(
        metadata={
            "name": "publicHolidayName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    public_holiday_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_publicHolidayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
