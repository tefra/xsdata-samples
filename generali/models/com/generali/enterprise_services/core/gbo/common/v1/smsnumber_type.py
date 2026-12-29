from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.core_types.v1.text_type import (
    TextType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbo/common/v1"


@dataclass(kw_only=True)
class SmsnumberType:
    """
    The definition for an SMS number.

    :ivar full_number_text: The full SMS number.
    """

    class Meta:
        name = "SMSNumberType"

    full_number_text: TextType = field(
        metadata={
            "name": "FullNumberText",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/v1",
        }
    )
