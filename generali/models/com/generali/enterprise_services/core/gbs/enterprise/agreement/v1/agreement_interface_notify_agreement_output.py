from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbs.enterprise.agreement.v1.agreement_interface_notify_agreement_output_body import (
    AgreementInterfaceNotifyAgreementOutputBody,
)
from generali.models.com.generali.enterprise_services.core.gbs.enterprise.agreement.v1.agreement_interface_notify_agreement_output_header import (
    AgreementInterfaceNotifyAgreementOutputHeader,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbs/enterprise/agreement/v1"
)


@dataclass(kw_only=True)
class AgreementInterfaceNotifyAgreementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: AgreementInterfaceNotifyAgreementOutputHeader | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: AgreementInterfaceNotifyAgreementOutputBody = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )
