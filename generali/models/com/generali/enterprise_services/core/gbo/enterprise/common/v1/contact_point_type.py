from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_simple_component_type import (
    BaseSimpleComponentType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.email_address_full_type import (
    EmailAddressFullType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.geography_type import (
    GeographyType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.telephone_number_type import (
    TelephoneNumberType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class ContactPointType(BaseSimpleComponentType):
    """
    A type defining a contact point.

    This is the address at which someone or something may be contacted.

    :ivar email: The contact point is an Email Address.
    :ivar telephone: Telephone as contact point
    :ivar postal: Postal as contact point
    :ivar sms: SMS as contact point
    :ivar fax: SMS as contact point
    """

    email: EmailAddressFullType | None = field(
        default=None,
        metadata={
            "name": "Email",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    telephone: TelephoneNumberType | None = field(
        default=None,
        metadata={
            "name": "Telephone",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    postal: GeographyType | None = field(
        default=None,
        metadata={
            "name": "Postal",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    sms: TelephoneNumberType | None = field(
        default=None,
        metadata={
            "name": "SMS",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
    fax: TelephoneNumberType | None = field(
        default=None,
        metadata={
            "name": "Fax",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
