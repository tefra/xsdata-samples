from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.materials_tech_set_complex_type import (
    MaterialsTechSetComplexType,
)

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectMaterialsTechWrap:
    """
    - ab: A wrapper for information about materials and techniques used for
      or incorporated in the object/work in focus.
    - ab: Object Materials/Techniques Wrapper

    :ivar object_materials_tech_set:

        - ab: A set of display and index elements for materials and
          techniques used for or incorporated in the object/work in
          focus.
        - ab: Object Materials/Techniques Set
    """

    class Meta:
        name = "objectMaterialsTechWrap"
        namespace = "http://www.lido-schema.org"

    object_materials_tech_set: list[MaterialsTechSetComplexType] = field(
        default_factory=list,
        metadata={
            "name": "objectMaterialsTechSet",
            "type": "Element",
        },
    )
