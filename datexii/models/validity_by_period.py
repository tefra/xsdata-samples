from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.status_validity import StatusValidity

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ValidityByPeriod(StatusValidity):
    validity_time_specification: OverallPeriod = field(
        metadata={
            "name": "validityTimeSpecification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    validity_by_period_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_validityByPeriodExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
