from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.means_of_payment_enum_4 import MeansOfPaymentEnum4
from datexii.models.multilingual_string import MultilingualString
from datexii.models.payment_brands_enum_4 import PaymentBrandsEnum4
from datexii.models.payment_mode_enum_2 import PaymentModeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Payment:
    payment_mode: list[PaymentModeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "paymentMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    payment_means: list[MeansOfPaymentEnum4] = field(
        default_factory=list,
        metadata={
            "name": "paymentMeans",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    other_payment_means: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "otherPaymentMeans",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    brands_accepted: list[PaymentBrandsEnum4] = field(
        default_factory=list,
        metadata={
            "name": "brandsAccepted",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    other_brands_accepted: list[str] = field(
        default_factory=list,
        metadata={
            "name": "otherBrandsAccepted",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    payment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_paymentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
