from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.type_fare_pull_1 import TypeFarePull1
from travelport.models.type_fee_info_1 import TypeFeeInfo1
from travelport.models.type_form_of_refund import TypeFormOfRefund
from travelport.models.type_tax_1 import TypeTax1
from travelport.models.type_tax_info_1 import TypeTaxInfo1

__NAMESPACE__ = "http://www.travelport.com/schema/common_v52_0"


@dataclass(kw_only=True)
class AirExchangeInfo1:
    """
    Provides results of a exchange quote.

    Parameters
    ----------
    total_penalty_tax_info
    paid_tax
    ticket_fee_info
        Used for rapid reprice. Providers: 1G/1V/1P/1S/1A
    reason
        Used for rapid reprice. The reason code or text is returned if the
        PricingTag is not equal to A, and explains why A was not returned.
        Providers: 1G/1V/1P/1S/1A
    fee_info
    tax_info
        Itinerary level taxes
    exchange_amount
    base_fare
    equivalent_base_fare
    taxes
    change_fee
    forfeit_amount
    refundable
    exchangeable
    first_class_upgrade
    ticket_by_date
    pricing_tag
    equivalent_change_fee
    equivalent_exchange_amount
    add_collection
    residual_value
    total_residual_value
    original_flight_value
    flown_segment_value
    bulk_ticket_advisory
    fare_pull
    passenger_type_code
    passenger_count
    form_of_refund
        How the refund will be issued. Values will be MCO or FormOfPayment
    refund
        Total refund amount.
    """

    class Meta:
        name = "AirExchangeInfo"
        namespace = "http://www.travelport.com/schema/common_v52_0"

    total_penalty_tax_info: AirExchangeInfo1.TotalPenaltyTaxInfo | None = (
        field(
            default=None,
            metadata={
                "name": "TotalPenaltyTaxInfo",
                "type": "Element",
            },
        )
    )
    paid_tax: list[TypeTax1] = field(
        default_factory=list,
        metadata={
            "name": "PaidTax",
            "type": "Element",
            "max_occurs": 999,
        },
    )
    ticket_fee_info: list[AirExchangeInfo1.TicketFeeInfo] = field(
        default_factory=list,
        metadata={
            "name": "TicketFeeInfo",
            "type": "Element",
            "max_occurs": 999,
        },
    )
    reason: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Reason",
            "type": "Element",
            "max_occurs": 999,
        },
    )
    fee_info: list[TypeFeeInfo1] = field(
        default_factory=list,
        metadata={
            "name": "FeeInfo",
            "type": "Element",
            "max_occurs": 999,
        },
    )
    tax_info: list[TypeTaxInfo1] = field(
        default_factory=list,
        metadata={
            "name": "TaxInfo",
            "type": "Element",
            "max_occurs": 999,
        },
    )
    exchange_amount: str = field(
        metadata={
            "name": "ExchangeAmount",
            "type": "Attribute",
        }
    )
    base_fare: str | None = field(
        default=None,
        metadata={
            "name": "BaseFare",
            "type": "Attribute",
        },
    )
    equivalent_base_fare: str | None = field(
        default=None,
        metadata={
            "name": "EquivalentBaseFare",
            "type": "Attribute",
        },
    )
    taxes: str | None = field(
        default=None,
        metadata={
            "name": "Taxes",
            "type": "Attribute",
        },
    )
    change_fee: str | None = field(
        default=None,
        metadata={
            "name": "ChangeFee",
            "type": "Attribute",
        },
    )
    forfeit_amount: str | None = field(
        default=None,
        metadata={
            "name": "ForfeitAmount",
            "type": "Attribute",
        },
    )
    refundable: bool | None = field(
        default=None,
        metadata={
            "name": "Refundable",
            "type": "Attribute",
        },
    )
    exchangeable: bool | None = field(
        default=None,
        metadata={
            "name": "Exchangeable",
            "type": "Attribute",
        },
    )
    first_class_upgrade: bool | None = field(
        default=None,
        metadata={
            "name": "FirstClassUpgrade",
            "type": "Attribute",
        },
    )
    ticket_by_date: str | None = field(
        default=None,
        metadata={
            "name": "TicketByDate",
            "type": "Attribute",
        },
    )
    pricing_tag: str | None = field(
        default=None,
        metadata={
            "name": "PricingTag",
            "type": "Attribute",
        },
    )
    equivalent_change_fee: str | None = field(
        default=None,
        metadata={
            "name": "EquivalentChangeFee",
            "type": "Attribute",
        },
    )
    equivalent_exchange_amount: str | None = field(
        default=None,
        metadata={
            "name": "EquivalentExchangeAmount",
            "type": "Attribute",
        },
    )
    add_collection: str | None = field(
        default=None,
        metadata={
            "name": "AddCollection",
            "type": "Attribute",
        },
    )
    residual_value: str | None = field(
        default=None,
        metadata={
            "name": "ResidualValue",
            "type": "Attribute",
        },
    )
    total_residual_value: str | None = field(
        default=None,
        metadata={
            "name": "TotalResidualValue",
            "type": "Attribute",
        },
    )
    original_flight_value: str | None = field(
        default=None,
        metadata={
            "name": "OriginalFlightValue",
            "type": "Attribute",
        },
    )
    flown_segment_value: str | None = field(
        default=None,
        metadata={
            "name": "FlownSegmentValue",
            "type": "Attribute",
        },
    )
    bulk_ticket_advisory: bool | None = field(
        default=None,
        metadata={
            "name": "BulkTicketAdvisory",
            "type": "Attribute",
        },
    )
    fare_pull: TypeFarePull1 | None = field(
        default=None,
        metadata={
            "name": "FarePull",
            "type": "Attribute",
        },
    )
    passenger_type_code: str | None = field(
        default=None,
        metadata={
            "name": "PassengerTypeCode",
            "type": "Attribute",
            "min_length": 3,
            "max_length": 5,
        },
    )
    passenger_count: int | None = field(
        default=None,
        metadata={
            "name": "PassengerCount",
            "type": "Attribute",
        },
    )
    form_of_refund: TypeFormOfRefund | None = field(
        default=None,
        metadata={
            "name": "FormOfRefund",
            "type": "Attribute",
        },
    )
    refund: str | None = field(
        default=None,
        metadata={
            "name": "Refund",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class TotalPenaltyTaxInfo:
        penalty_tax_info: list[TypeTax1] = field(
            default_factory=list,
            metadata={
                "name": "PenaltyTaxInfo",
                "type": "Element",
                "max_occurs": 999,
            },
        )
        total_penalty_tax: str | None = field(
            default=None,
            metadata={
                "name": "TotalPenaltyTax",
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class TicketFeeInfo:
        base: str | None = field(
            default=None,
            metadata={
                "name": "Base",
                "type": "Attribute",
            },
        )
        tax: str | None = field(
            default=None,
            metadata={
                "name": "Tax",
                "type": "Attribute",
            },
        )
        total: str | None = field(
            default=None,
            metadata={
                "name": "Total",
                "type": "Attribute",
            },
        )
