from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.payment_brands_enum_3 import PaymentBrandsEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class BrandsAcceptedCodeList:
    brands_accepted_list: PaymentBrandsEnum3 = field(
        metadata={
            "name": "brandsAcceptedList",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    brands_accepted_code_list_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_brandsAcceptedCodeListExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
