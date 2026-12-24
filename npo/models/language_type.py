from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.language_usage_enum import LanguageUsageEnum

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class LanguageType:
    class Meta:
        name = "languageType"

    value: str = field()
    code: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"(\w){2,4}(-\w{2}(-\w+)?)?",
        },
    )
    usage: LanguageUsageEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
