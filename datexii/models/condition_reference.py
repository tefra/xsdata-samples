from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.predefined_condition_versioned_reference_1 import (
    PredefinedConditionVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ConditionReference(Condition1):
    reference: PredefinedConditionVersionedReference1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    condition_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_conditionReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
