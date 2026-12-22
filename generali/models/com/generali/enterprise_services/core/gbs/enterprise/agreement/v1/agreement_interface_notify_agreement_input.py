from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbs.enterprise.agreement.v1.agreement_interface_notify_agreement_input_body import (
    AgreementInterfaceNotifyAgreementInputBody,
)
from generali.models.com.generali.enterprise_services.core.gbs.enterprise.agreement.v1.agreement_interface_notify_agreement_input_header import (
    AgreementInterfaceNotifyAgreementInputHeader,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbs/enterprise/agreement/v1"
)


@dataclass(kw_only=True)
class AgreementInterfaceNotifyAgreementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: AgreementInterfaceNotifyAgreementInputHeader | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: AgreementInterfaceNotifyAgreementInputBody = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )
