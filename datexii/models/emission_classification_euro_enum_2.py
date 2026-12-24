from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.emission_classification_euro_enum_1 import (
    EmissionClassificationEuroEnum1,
)
from datexii.models.emission_classification_euro_enum_extension_type import (
    EmissionClassificationEuroEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class EmissionClassificationEuroEnum2:
    class Meta:
        name = "_EmissionClassificationEuroEnum"

    value: EmissionClassificationEuroEnum1 = field()
    extended_value: EmissionClassificationEuroEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
