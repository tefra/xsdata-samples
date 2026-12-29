from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.headers.v1.base_header_type import (
    BaseHeaderType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/headers/v1"
)


@dataclass(kw_only=True)
class BaseSystemTraceabilityType(BaseHeaderType):
    """
    The base type for the source and destination system information in the
    header.

    :ivar country_code: The ISO3166-2 country code.
    :ivar country_name: The name of the country in which the system
        resides.
    :ivar language_code: The ISO639-1 language code.
    :ivar operator_name: The organisation that operates the system.
    :ivar system_id: The logical identifier of the system.
    :ivar system_name: The logical name of the system.
    """

    country_code: str | None = field(
        default=None,
        metadata={
            "name": "CountryCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "pattern": r"^(?:[A-Z][A-Z])$",
        },
    )
    country_name: str | None = field(
        default=None,
        metadata={
            "name": "CountryName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
        },
    )
    language_code: str | None = field(
        default=None,
        metadata={
            "name": "LanguageCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
        },
    )
    operator_name: str | None = field(
        default=None,
        metadata={
            "name": "OperatorName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
        },
    )
    system_id: str | None = field(
        default=None,
        metadata={
            "name": "SystemID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
        },
    )
    system_name: str | None = field(
        default=None,
        metadata={
            "name": "SystemName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
        },
    )
