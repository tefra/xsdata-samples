from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectWorkTypeWrap:
    """
    - ab: A wrapper for structured information about the object/work type.
    - ab: Object/Work Type Wrapper

    :ivar object_work_type: An index element for the specific kind of
        the object/work in focus.

        Note that indexing Object/Work Type is mandatory.

        Repeated if the object/work type is further typified under
        different aspects, such as by form or by function. If the
        object/work in focus is a Group-level record, repeat for
        identifying all or the most important items of the group.

        - ab: Object/Work Type
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#objectWorkType">Object/Work
        Type</ns0:ref>
    """

    class Meta:
        name = "objectWorkTypeWrap"
        namespace = "http://www.lido-schema.org"

    object_work_type: list[ObjectWorkTypeWrap.ObjectWorkType] = field(
        default_factory=list,
        metadata={
            "name": "objectWorkType",
            "type": "Element",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class ObjectWorkType(ConceptComplexType):
        """
        :ivar type_value: An attribute further qualifying the particular
            aspect of the object/work type. Values for this attribute
            are commonly referred to as guide terms or node labels.

            Examples may include aspects like by form, by function, by
            material or technique, or by subject.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#objectWorkType_type">Type
            of Object/Work Type</ns0:ref>
        :ivar sortorder:
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
