from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.validity_status_enum_2 import ValidityStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Validity:
    validity_status: ValidityStatusEnum2 = field(
        metadata={
            "name": "validityStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    overrunning: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    validity_time_specification: OverallPeriod = field(
        metadata={
            "name": "validityTimeSpecification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    validity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_validityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
