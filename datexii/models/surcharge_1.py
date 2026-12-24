from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.refund_type_enum_3 import RefundTypeEnum3
from datexii.models.surcharge_type_enum_3 import SurchargeTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Surcharge1:
    class Meta:
        name = "Surcharge"

    surcharge_type: SurchargeTypeEnum3 = field(
        metadata={
            "name": "surchargeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    value: Decimal | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    rate: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    trigger: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    refund: RefundTypeEnum3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    label_for_display: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "labelForDisplay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    surcharge_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_surchargeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
