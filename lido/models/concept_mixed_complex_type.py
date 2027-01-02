from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.lang_value import LangValue
from lido.models.term_complex_type import TermComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ConceptMixedComplexType:
    """
    Defines mixed content.

    Allows either elements as defined in <ns0:ref
    xmlns:ns0="http://www.tei-c.org/ns/1.0"
    target="#conceptComplexType">Concept complex type</ns0:ref> or simple
    text as described in <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
    target="#textComplexType">Text complex type</ns0:ref>.

    Note that these types are mutually exclusive.
    """

    class Meta:
        name = "conceptMixedComplexType"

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
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "conceptID",
                    "type": IdentifierComplexType,
                    "namespace": "http://www.lido-schema.org",
                },
                {
                    "name": "term",
                    "type": TermComplexType,
                    "namespace": "http://www.lido-schema.org",
                },
            ),
        },
    )
