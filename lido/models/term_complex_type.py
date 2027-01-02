from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.added_search_term_value import AddedSearchTermValue
from lido.models.lang_value import LangValue

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class TermComplexType:
    """
    Defines information about a word or phrase used to designate a concept
    for indexing.
    """

    class Meta:
        name = "termComplexType"

    value: str = field()
    pref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    added_search_term: AddedSearchTermValue = field(
        default=AddedSearchTermValue.NO,
        metadata={
            "name": "addedSearchTerm",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    encodinganalog: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    label: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
