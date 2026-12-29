from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.telephone_number_country_code_type import (
    TelephoneNumberCountryCodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.telephone_number_identification_code_type import (
    TelephoneNumberIdentificationCodeType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.telephone_number_subscriber_number_type import (
    TelephoneNumberSubscriberNumberType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class TelephoneNumberType:
    """
    A definition of a land line telephone number or MSISDN.

    :ivar full_number_text: The full telephone number, e.g. +44 0790 028
        2454
    :ivar country_code_text: The Country Code of the Telephone Number,
        1-3 digits.
    :ivar identification_code_text: The Identification Code or
        Destination Code of the Telephone Number, 1-3 digits.
    :ivar subscriber_number_text: The Subscriber Number of the Telephone
        Number, 1-3 digits.
    """

    full_number_text: TextType = field(
        metadata={
            "name": "FullNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
        }
    )
    country_code_text: TelephoneNumberCountryCodeType | None = field(
        default=None,
        metadata={
            "name": "CountryCodeText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
        },
    )
    identification_code_text: TelephoneNumberIdentificationCodeType | None = (
        field(
            default=None,
            metadata={
                "name": "IdentificationCodeText",
                "type": "Element",
                "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
            },
        )
    )
    subscriber_number_text: TelephoneNumberSubscriberNumberType | None = field(
        default=None,
        metadata={
            "name": "SubscriberNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
        },
    )
