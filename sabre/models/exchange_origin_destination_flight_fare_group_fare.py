from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.fare_details_type import FareDetailsType

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class ExchangeOriginDestinationFlightFareGroupFare(FareDetailsType):
    class Meta:
        global_type = False

    adjustment: (
        ExchangeOriginDestinationFlightFareGroupFare.Adjustment | None
    ) = field(
        default=None,
        metadata={
            "name": "Adjustment",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )

    @dataclass(kw_only=True)
    class Adjustment:
        """
        Attributes:
            value: Adjustment Value, can be positive or negative, number
                or percentage
            currency: Currency of Adjustment's Value
            group: Markup/Discount Group
        """

        value: str = field(
            metadata={
                "name": "Value",
                "type": "Attribute",
                "pattern": r"^(?:(\+|-)?([0-9]+(\.[0-9]*)?|\.[0-9]+)%?)$",
            }
        )
        currency: str | None = field(
            default=None,
            metadata={
                "name": "Currency",
                "type": "Attribute",
                "pattern": r"^(?:[a-zA-Z]{3})$",
            },
        )
        group: int | None = field(
            default=None,
            metadata={
                "name": "Group",
                "type": "Attribute",
            },
        )
