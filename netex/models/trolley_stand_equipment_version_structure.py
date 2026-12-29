from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .payment_method_enumeration import PaymentMethodEnumeration
from .site_equipment_version_structure import SiteEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrolleyStandEquipmentVersionStructure(SiteEquipmentVersionStructure):
    """
    Type for a Trolley Stand EQUIPMENT.

    Attributes:
        free_to_use: Whether Trolley is free or if a payment is
            required.
        charge: Charge for using a trolley.
        currency: Currency of Charge for using the facility.
        payment_methods: Allowed methods of payment.
    """

    class Meta:
        name = "TrolleyStandEquipment_VersionStructure"

    free_to_use: bool | None = field(
        default=None,
        metadata={
            "name": "FreeToUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    charge: Decimal | None = field(
        default=None,
        metadata={
            "name": "Charge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "name": "Currency",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_length": 3,
            "max_length": 3,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
