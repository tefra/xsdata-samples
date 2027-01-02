from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class IdentifierComplexType:
    """
    Defines information about the identifier used, including its type,
    source, or label.

    :ivar value:
    :ivar pref:
    :ivar type_value: An attribute for the particular kind of identifier
        used, whether it is an IRI, a URI, or a Local identifier.

        Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#identifier_type">Type
        of Identifier</ns0:ref>
    :ivar source:
    :ivar encodinganalog:
    :ivar label:
    """

    class Meta:
        name = "identifierComplexType"

    value: str = field()
    pref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        }
    )
    source: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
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
