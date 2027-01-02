from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.appellation_complex_type import AppellationComplexType
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.text_complex_type import TextComplexType
from lido.models.web_resource_complex_type import WebResourceComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectComplexType:
    """
    Defines information about an object or a work related to the
    object/work in focus.

    :ivar object_web_resource: A text element providing an URL reference
        to a description of the object or work related to the
        object/work in focus.

        Usually a resource in the World Wide Web.

        - ab: Object Web Resource
        - ab: Free text
    :ivar object_id: An identifier of the referenced object or work.

        Repeatable for identifiers from different authority files or
        other sources. The recommended method, however, is to reference
        equivalent resources using the <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.w3.org/TR/owl-ref/#sameAs-def">owl:sameAs</ns0:ref>
        property, stating that two or more URIs identify the same
        individual entity.

        Object Identifier
    :ivar w3_org_2002_07_owl_element:
    :ivar object_type:

        - ab: An index element for the particular kind of object or work
          in focus.
        - ab: Object Type
        - ab: Controlled terminology

        To be determined by application profiles. If the object is a
        collection, refer to LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#objectType">Object
        Type</ns0:ref>
    :ivar object_name:

        - ab: A text element for the object/work in focus as an
          individual entity, such as a title or a proper name.
        - ab: Object Name
    :ivar object_note:

        - ab: A text element for further descriptive information about
          the object/work in focus, including actor, and other
          information as necessary for clarity.
        - ab: Object Note
        - ab: Free text
    """

    class Meta:
        name = "objectComplexType"

    object_web_resource: list[WebResourceComplexType] = field(
        default_factory=list,
        metadata={
            "name": "objectWebResource",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    object_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "objectID",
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
    object_type: list[ConceptComplexType] = field(
        default_factory=list,
        metadata={
            "name": "objectType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    object_name: list[ObjectComplexType.ObjectName] = field(
        default_factory=list,
        metadata={
            "name": "objectName",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    object_note: list[ObjectComplexType.ObjectNote] = field(
        default_factory=list,
        metadata={
            "name": "objectNote",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class ObjectName(AppellationComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        pref: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class ObjectNote(TextComplexType):
        """
        :ivar type_value: An attribute for the particular kind of note.

            Note that this type attribute is primarily intended for use
            in application profiles.

            - ab: Controlled
            - ab: To be determined by application profiles.
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
