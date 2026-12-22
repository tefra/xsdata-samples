from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbs.enterprise.agreement.v1.agreement_interface_notify_agreement_output_body import (
    AgreementInterfaceNotifyAgreementOutputBody,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbs/enterprise/agreement/v1"
)


@dataclass(kw_only=True)
class AgreementInterfaceNotifyAgreementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: AgreementInterfaceNotifyAgreementOutputBody = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )
