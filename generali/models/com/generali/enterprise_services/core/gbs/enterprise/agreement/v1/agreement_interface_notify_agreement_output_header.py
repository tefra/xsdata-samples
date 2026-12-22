from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbs/enterprise/agreement/v1"
)


@dataclass(kw_only=True)
class AgreementInterfaceNotifyAgreementOutputHeader:
    class Meta:
        global_type = False

    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
