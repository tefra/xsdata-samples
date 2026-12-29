from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.given_name import (
    GivenName,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.language_atts_language import (
    LanguageAttsLanguage,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.name_name_style import (
    NameNameStyle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.prefix import Prefix
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.suffix import Suffix
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.surname import (
    Surname,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Name:
    class Meta:
        name = "name"
        namespace = "http://www.crossref.org/schema/5.5.0"

    surname: Surname | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    given_name: GivenName | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prefix: Prefix | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    suffix: Suffix | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    content_type: object | None = field(
        default=None,
        metadata={
            "name": "content-type",
            "type": "Attribute",
        },
    )
    name_style: NameNameStyle = field(
        default=NameNameStyle.WESTERN,
        metadata={
            "name": "name-style",
            "type": "Attribute",
        },
    )
    specific_use: object | None = field(
        default=None,
        metadata={
            "name": "specific-use",
            "type": "Attribute",
        },
    )
    language: LanguageAttsLanguage | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
