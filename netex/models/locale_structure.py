from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .language_usage_structure import LanguageUsageStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LocaleStructure:
    """
    Type describing common locale dependent properties.

    Attributes:
        time_zone_offset: Timezone offset from Greenwich at LOCALE.
        time_zone: Timezone name at LOCALE.
        summer_time_zone_offset: Summer timezone offset if different
            from Time zone offset.
        summer_time_zone: Summer Time zone name at LOCALE.
        default_language: Default Language for LOCALE. Assume language
            use is "normally used"
        languages: Languages supported at LOCALE.
    """

    time_zone_offset: Decimal | None = field(
        default=None,
        metadata={
            "name": "TimeZoneOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_zone: str | None = field(
        default=None,
        metadata={
            "name": "TimeZone",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    summer_time_zone_offset: Decimal | None = field(
        default=None,
        metadata={
            "name": "SummerTimeZoneOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    summer_time_zone: str | None = field(
        default=None,
        metadata={
            "name": "SummerTimeZone",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    default_language: str | None = field(
        default=None,
        metadata={
            "name": "DefaultLanguage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    languages: LocaleStructure.Languages | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class Languages:
        """
        Attributes:
            language_usage: Language usage.
        """

        language_usage: Sequence[LanguageUsageStructure] = field(
            default_factory=list,
            metadata={
                "name": "LanguageUsage",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
