from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.eligibility_1 import Eligibility1
from datexii.models.extension_type import ExtensionType
from datexii.models.rate_discount_1 import RateDiscount1
from datexii.models.right_specification_1 import RightSpecification1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RateEligibility:
    priority: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    combinable: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_discount: RateDiscount1 | None = field(
        default=None,
        metadata={
            "name": "rateDiscount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    eligibility: Eligibility1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    right_specification: list[RightSpecification1] = field(
        default_factory=list,
        metadata={
            "name": "rightSpecification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_eligibility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateEligibilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
