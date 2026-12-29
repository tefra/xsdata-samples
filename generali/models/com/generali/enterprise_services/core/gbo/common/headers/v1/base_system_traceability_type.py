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
    """

    country_code: str | None = field(
        default=None,
        metadata={
            "name": "CountryCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "pattern": r"^(?:[A-Z][A-Z])$",
            "doc": "The ISO3166-2 country code.",
        },
    )
    country_name: str | None = field(
        default=None,
        metadata={
            "name": "CountryName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": "The name of the country in which the system resides.",
        },
    )
    language_code: str | None = field(
        default=None,
        metadata={
            "name": "LanguageCode",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": "The ISO639-1 language code.",
        },
    )
    operator_name: str | None = field(
        default=None,
        metadata={
            "name": "OperatorName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": "The organisation that operates the system.",
        },
    )
    system_id: str | None = field(
        default=None,
        metadata={
            "name": "SystemID",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": "The logical identifier of the system.",
        },
    )
    system_name: str | None = field(
        default=None,
        metadata={
            "name": "SystemName",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/common/headers/v1",
            "doc": "The logical name of the system.",
        },
    )
