from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class RetrofittingCondition(Condition1):
    retrofitting_possible: bool = field(
        metadata={
            "name": "retrofittingPossible",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    url_for_further_information: str | None = field(
        default=None,
        metadata={
            "name": "urlForFurtherInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    retrofitting_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_retrofittingConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
