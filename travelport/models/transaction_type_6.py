from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.attr_flex_shopping_tier_6 import AttrFlexShoppingTier6
from travelport.models.type_booking_transactions_allowed_6 import (
    TypeBookingTransactionsAllowed6,
)
from travelport.models.type_transactions_allowed_6 import (
    TypeTransactionsAllowed6,
)

__NAMESPACE__ = "http://www.travelport.com/schema/common_v38_0"


@dataclass(kw_only=True)
class TransactionType6:
    """
    Configuration for products by type.

    Inheritable.

    Parameters
    ----------
    air
    hotel
    rail
    vehicle
    passive
        For true passive segments such as ground, cruise etc
    background_passive
        For behind the scenes or background passives Only
    """

    class Meta:
        name = "TransactionType"
        namespace = "http://www.travelport.com/schema/common_v38_0"

    air: TransactionType6.Air | None = field(
        default=None,
        metadata={
            "name": "Air",
            "type": "Element",
        },
    )
    hotel: TypeTransactionsAllowed6 | None = field(
        default=None,
        metadata={
            "name": "Hotel",
            "type": "Element",
        },
    )
    rail: TypeTransactionsAllowed6 | None = field(
        default=None,
        metadata={
            "name": "Rail",
            "type": "Element",
        },
    )
    vehicle: TypeTransactionsAllowed6 | None = field(
        default=None,
        metadata={
            "name": "Vehicle",
            "type": "Element",
        },
    )
    passive: TypeBookingTransactionsAllowed6 | None = field(
        default=None,
        metadata={
            "name": "Passive",
            "type": "Element",
        },
    )
    background_passive: TypeBookingTransactionsAllowed6 | None = field(
        default=None,
        metadata={
            "name": "BackgroundPassive",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class Air(TypeTransactionsAllowed6):
        """
        Parameters
        ----------
        tier
            Indicate the Tier Level
        days_enabled
            Allow or prohibit Flexible Days (within a date range) shopping
            option
        weekends_enabled
            Allow or prohibit Flexible Weekends shopping option
        airports_enabled
            Allow or prohibit Flexible Airport (choice of Origin and
            Destination airports) shopping option
        odenabled
            Allow or prohibit Flexible Origin and Destination (choice of
            airports within a radius) shopping option
        one_way_shop
            Allows or prohibits one way shopping functionality for the
            associated provisioning provider configuration
        flex_explore
            Allows or prohibits flex explore functionality for the
            associated provisioning provider configuration
        rapid_reprice_enabled
            Allows or prohibits rapid reprice functionality for the
            associated provisioning provider configuration. Providers: 1G/1V
        return_upsell_fare
            When set to “true”, Upsell information will be returned in the
            shop response.  Provider: 1G, 1V, 1P, 1J, ACH
        """

        tier: AttrFlexShoppingTier6 | None = field(
            default=None,
            metadata={
                "name": "Tier",
                "type": "Attribute",
            },
        )
        days_enabled: bool | None = field(
            default=None,
            metadata={
                "name": "DaysEnabled",
                "type": "Attribute",
            },
        )
        weekends_enabled: bool | None = field(
            default=None,
            metadata={
                "name": "WeekendsEnabled",
                "type": "Attribute",
            },
        )
        airports_enabled: bool | None = field(
            default=None,
            metadata={
                "name": "AirportsEnabled",
                "type": "Attribute",
            },
        )
        odenabled: bool | None = field(
            default=None,
            metadata={
                "name": "ODEnabled",
                "type": "Attribute",
            },
        )
        one_way_shop: bool | None = field(
            default=None,
            metadata={
                "name": "OneWayShop",
                "type": "Attribute",
            },
        )
        flex_explore: bool | None = field(
            default=None,
            metadata={
                "name": "FlexExplore",
                "type": "Attribute",
            },
        )
        rapid_reprice_enabled: bool | None = field(
            default=None,
            metadata={
                "name": "RapidRepriceEnabled",
                "type": "Attribute",
            },
        )
        return_upsell_fare: bool | None = field(
            default=None,
            metadata={
                "name": "ReturnUpsellFare",
                "type": "Attribute",
            },
        )
