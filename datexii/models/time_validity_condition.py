from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TimeValidityCondition(Condition1):
    implemented_validity: Validity | None = field(
        default=None,
        metadata={
            "name": "implementedValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    validity_by_order: Validity | None = field(
        default=None,
        metadata={
            "name": "validityByOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    time_validity_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_timeValidityConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
