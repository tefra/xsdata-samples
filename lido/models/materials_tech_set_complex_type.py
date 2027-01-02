from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.materials_tech_complex_type import MaterialsTechComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class MaterialsTechSetComplexType:
    """
    Defines display and index elements for materials and techniques
    information.

    :ivar display_materials_tech: A display element for materials and
        techniques, corresponding to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#materialsTech">Materials/Techniques</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Materials/Techniques
        - ab: Free text
    :ivar materials_tech: A set of structured information about
        materials and techniques used for or incorporated in the
        object/work in focus, for use in indexing and retrieval.

        Repeated for multiple parts, or if media and support are
        recorded seperately.

        Materials/Techniques
    """

    class Meta:
        name = "materialsTechSetComplexType"

    display_materials_tech: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayMaterialsTech",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    materials_tech: list[MaterialsTechComplexType] = field(
        default_factory=list,
        metadata={
            "name": "materialsTech",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
