from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType
from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class MaterialsTechComplexType:
    """
    Defines information about materials and techniques.

    Includes index elements, and possibly information about the extent and
    source.

    :ivar term_materials_tech:

        - ab: An index element for materials and techniques detected in
          an object/work.
        - ab: Term Materials/Techniques
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#termMaterialsTech">Term
        Materials/Techniques</ns0:ref>
    :ivar extent_materials_tech:

        - ab: An index element specifying the part of the object/work to
          which the materials or techniques in focus apply.
        - ab: Extent Materials/Techniques
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#extentMaterialsTech">Extent
        Materials/Techniques</ns0:ref>
    :ivar source_materials_tech:

        - ab: A text element identifying the source of information about
          materials and techniques, often used when citing a published
          source of watermarks.
        - ab: Source Materials/Techniques
        - ab: Free text
    """

    class Meta:
        name = "materialsTechComplexType"

    term_materials_tech: list[MaterialsTechComplexType.TermMaterialsTech] = (
        field(
            default_factory=list,
            metadata={
                "name": "termMaterialsTech",
                "type": "Element",
                "namespace": "http://www.lido-schema.org",
            },
        )
    )
    extent_materials_tech: list[ConceptMixedComplexType] = field(
        default_factory=list,
        metadata={
            "name": "extentMaterialsTech",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    source_materials_tech: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "sourceMaterialsTech",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class TermMaterialsTech(ConceptComplexType):
        """
        :ivar type_value: An attribute further qualifying the kind of
            materials or techniques used to create or modify an
            object/work.

            Examples may include implement, medium, or watermark.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#termMaterialsTech_type">Type
            of Term Materials/Techniques</ns0:ref>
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
