from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.classification_wrap import ClassificationWrap
from lido.models.object_work_type_wrap import ObjectWorkTypeWrap

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectClassificationWrap:
    """
    - ab: A wrapper for classification statements about the object/work in
      focus, including object/work type and classification.
    - ab: Object Classification Wrapper

    :ivar object_work_type_wrap: A wrapper for object/work types.
    :ivar classification_wrap: A wrapper for assignments of the
        object/work in focus to a classification scheme or schemes, and
        the type of scheme used.
    """

    class Meta:
        name = "objectClassificationWrap"
        namespace = "http://www.lido-schema.org"

    object_work_type_wrap: ObjectWorkTypeWrap = field(
        metadata={
            "name": "objectWorkTypeWrap",
            "type": "Element",
        }
    )
    classification_wrap: ClassificationWrap | None = field(
        default=None,
        metadata={
            "name": "classificationWrap",
            "type": "Element",
        },
    )
