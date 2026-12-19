from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.travelport.com/schema/common_v37_0"


@dataclass(kw_only=True)
class Penalty5:
    """
    Exchange penalty information.
    """

    class Meta:
        name = "Penalty"
        namespace = "http://www.travelport.com/schema/common_v37_0"

    cancel_refund: bool | None = field(
        default=None,
        metadata={
            "name": "CancelRefund",
            "type": "Attribute",
        },
    )
    non_refundable: bool | None = field(
        default=None,
        metadata={
            "name": "NonRefundable",
            "type": "Attribute",
        },
    )
    non_exchangeable: bool | None = field(
        default=None,
        metadata={
            "name": "NonExchangeable",
            "type": "Attribute",
        },
    )
    cancelation_penalty: bool | None = field(
        default=None,
        metadata={
            "name": "CancelationPenalty",
            "type": "Attribute",
        },
    )
    reissue_penalty: bool | None = field(
        default=None,
        metadata={
            "name": "ReissuePenalty",
            "type": "Attribute",
        },
    )
    non_reissue_penalty: bool | None = field(
        default=None,
        metadata={
            "name": "NonReissuePenalty",
            "type": "Attribute",
        },
    )
    ticket_refund_penalty: bool | None = field(
        default=None,
        metadata={
            "name": "TicketRefundPenalty",
            "type": "Attribute",
        },
    )
    charge_applicable: bool | None = field(
        default=None,
        metadata={
            "name": "ChargeApplicable",
            "type": "Attribute",
        },
    )
    charge_portion: bool | None = field(
        default=None,
        metadata={
            "name": "ChargePortion",
            "type": "Attribute",
        },
    )
    penalty_amount: str | None = field(
        default=None,
        metadata={
            "name": "PenaltyAmount",
            "type": "Attribute",
        },
    )
