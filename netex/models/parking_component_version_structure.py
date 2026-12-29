from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .multilingual_string import MultilingualString
from .site_component_version_structure import SiteComponentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingComponentVersionStructure(SiteComponentVersionStructure):
    """
    Type for a PARKING COMPONENT.

    Attributes:
        parking_payment_code: Payment Code associated with PARKING
            COMPONENT.
        label: Additional Label of PARKING COMPONENT.
        maximum_length: Maximum length of VEHICLE that can use PARKING
            COMPONENT.
        maximum_width: Maximum width of VEHICLE that can use PARKING
            COMPONENT.
        maximum_height: Maximum height of VEHICLE that can use PARKING
            COMPONENT.
        maximum_weight: Maximum weight of VEHICLE to use PARKING AREA.
    """

    class Meta:
        name = "ParkingComponent_VersionStructure"

    parking_payment_code: str | None = field(
        default=None,
        metadata={
            "name": "ParkingPaymentCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_length: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_weight: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumWeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
