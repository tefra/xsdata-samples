from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ClassificationWrap:
    """
    - ab: A wrapper for assignments of the object/work in focus to one or
      more classification schemes, and the type of scheme used.
    - ab: Classification Wrapper

    :ivar classification: An index element assigning an object/work to a
        classification or other vocabulary scheme that groups similar
        objects together on the basis of defined characteristics.

        Repeated if the object/work is assigned to multiple schemes.

        - ab: Classification
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#classification">Classification</ns0:ref>
    """

    class Meta:
        name = "classificationWrap"
        namespace = "http://www.lido-schema.org"

    classification: list[ClassificationWrap.Classification] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class Classification(ConceptComplexType):
        """
        :ivar type_value:

            - ab: An attribute for the particular kind of scheme used
              for the classification of an object/work, whether it is,
              for instance, based on object genres or subject
              categories.
            - ab: Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#classification_type">Type
            of Classification</ns0:ref>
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
