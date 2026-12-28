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
            "pattern": r"^(?:([^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]){2,4}(-[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]{2}(-[^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]+)?)?)$",
        },
    )
    usage: LanguageUsageEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
