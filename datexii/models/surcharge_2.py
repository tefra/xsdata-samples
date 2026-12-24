from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.refund_type_enum_4 import RefundTypeEnum4
from datexii.models.surcharge_type_enum_4 import SurchargeTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Surcharge2:
    class Meta:
        name = "Surcharge"

    surcharge_type: SurchargeTypeEnum4 = field(
        metadata={
            "name": "surchargeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    value: Decimal | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    rate: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    trigger: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    refund: RefundTypeEnum4 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    label_for_display: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "labelForDisplay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    surcharge_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_surchargeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
