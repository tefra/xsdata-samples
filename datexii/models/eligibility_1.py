from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.qualification_1 import Qualification1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Eligibility1:
    class Meta:
        name = "Eligibility"

    eligibility_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "eligibilityName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    qualification: list[Qualification1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    eligibility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_eligibilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
