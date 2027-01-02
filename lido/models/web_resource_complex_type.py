from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.lang_value import LangValue

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class WebResourceComplexType:
    """
    Defines a reference to a URL of a web resource that describes or
    represents the entity in focus, for example, the object/work, resource
    or metadata record.

    Note that this web reference differs from an identifier for the item
    itself.

    :ivar value:
    :ivar pref:
    :ivar format_resource:

        - ab: An attribute indicating the internet media type of the
          given web resource.
        - ab: Controlled values

        Refer to <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="http://www.iana.org/assignments/media-types/">IANA media
        types</ns0:ref>
    :ivar lang:
    :ivar encodinganalog:
    :ivar label:
    """

    class Meta:
        name = "webResourceComplexType"

    value: str = field()
    pref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    format_resource: str | None = field(
        default=None,
        metadata={
            "name": "formatResource",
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
