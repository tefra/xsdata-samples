from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PaymentByMobileStructure:
    """
    Type for Payment By Mobile details.

    Attributes:
        phone_number_to_pay: Phone number to call or text to pay.
        support_phone_number: Phone number for support.
        payment_url: URL to make payment.
        payment_app_download_url: URL to download app to pay.
    """

    phone_number_to_pay: str | None = field(
        default=None,
        metadata={
            "name": "PhoneNumberToPay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    support_phone_number: str | None = field(
        default=None,
        metadata={
            "name": "SupportPhoneNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_url: str | None = field(
        default=None,
        metadata={
            "name": "PaymentUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_app_download_url: str | None = field(
        default=None,
        metadata={
            "name": "PaymentAppDownloadUrl",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
