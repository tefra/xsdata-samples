from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.gov.nih.nlm.ncbi.jats1.given_names import GivenNames
from crossref.models.gov.nih.nlm.ncbi.jats1.name_name_style import (
    NameNameStyle,
)
from crossref.models.gov.nih.nlm.ncbi.jats1.prefix import Prefix
from crossref.models.gov.nih.nlm.ncbi.jats1.suffix import Suffix
from crossref.models.gov.nih.nlm.ncbi.jats1.surname import Surname
from crossref.models.xml.lang_value import LangValue

__NAMESPACE__ = "http://www.ncbi.nlm.nih.gov/JATS1"


@dataclass(kw_only=True)
class Name:
    """
    <div> <h3>Name of Person (Structured)</h3> </div>.
    """

    class Meta:
        name = "name"
        namespace = "http://www.ncbi.nlm.nih.gov/JATS1"

    surname: Surname | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    given_names: GivenNames | None = field(
        default=None,
        metadata={
            "name": "given-names",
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
    content_type: str | None = field(
        default=None,
        metadata={
            "name": "content-type",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    name_style: NameNameStyle = field(
        default=NameNameStyle.WESTERN,
        metadata={
            "name": "name-style",
            "type": "Attribute",
        },
    )
    specific_use: str | None = field(
        default=None,
        metadata={
            "name": "specific-use",
            "type": "Attribute",
        },
    )
    base: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
