from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.brands_accepted_code_list import BrandsAcceptedCodeList
from datexii.models.brands_accepted_text import BrandsAcceptedText
from datexii.models.extension_type import ExtensionType
from datexii.models.means_of_payment_enum_3 import MeansOfPaymentEnum3
from datexii.models.payment_timing_enum_2 import PaymentTimingEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class PaymentMethod:
    payment_means: list[MeansOfPaymentEnum3] = field(
        default_factory=list,
        metadata={
            "name": "paymentMeans",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    payment_mode: list[PaymentTimingEnum2] = field(
        default_factory=list,
        metadata={
            "name": "paymentMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    brands_accepted_text: list[BrandsAcceptedText] = field(
        default_factory=list,
        metadata={
            "name": "brandsAcceptedText",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    brands_accepted_code_list: list[BrandsAcceptedCodeList] = field(
        default_factory=list,
        metadata={
            "name": "brandsAcceptedCodeList",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    payment_method_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_paymentMethodExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
