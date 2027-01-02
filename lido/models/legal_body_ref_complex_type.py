from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.appellation_complex_type import AppellationComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.web_resource_complex_type import WebResourceComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class LegalBodyRefComplexType:
    """
    Defines reference information to a legal body.

    :ivar legal_body_id: An identifier for a person or a group of
        persons, such as a family or an organization like a corporate
        body, a government agency, or a firm.

        Repeatable for identifiers from different authority files or
        other sources. The recommended method, however, is to reference
        equivalent resources using the <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.w3.org/TR/owl-ref/#sameAs-def">owl:sameAs</ns0:ref>
        property, stating that two or more URIs identify the same
        individual entity.

        Legal Body Identifier
    :ivar w3_org_2002_07_owl_element:
    :ivar legal_body_name: A text element for an appellation of the
        individual person or group of persons referred to as legal body.

        Legal Body Name
    :ivar legal_body_weblink: A text element providing an URL reference
        to a web resource of the person or group of persons referred to
        as legal body.

        - ab: Legal Body Weblink
        - ab: Free text
    """

    class Meta:
        name = "legalBodyRefComplexType"

    legal_body_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "legalBodyID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    w3_org_2002_07_owl_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "http://www.w3.org/2002/07/owl#",
            "process_contents": "skip",
        },
    )
    legal_body_name: list[AppellationComplexType] = field(
        default_factory=list,
        metadata={
            "name": "legalBodyName",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    legal_body_weblink: list[WebResourceComplexType] = field(
        default_factory=list,
        metadata={
            "name": "legalBodyWeblink",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
