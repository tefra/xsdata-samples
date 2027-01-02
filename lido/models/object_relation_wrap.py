from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.related_works_wrap import RelatedWorksWrap
from lido.models.subject_wrap import SubjectWrap

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectRelationWrap:
    """
    - ab: A wrapper for structured information indicating related subject
      matter and related objects or works.
    - ab: Object Relation Wrapper
    """

    class Meta:
        name = "objectRelationWrap"
        namespace = "http://www.lido-schema.org"

    subject_wrap: SubjectWrap | None = field(
        default=None,
        metadata={
            "name": "subjectWrap",
            "type": "Element",
        },
    )
    related_works_wrap: RelatedWorksWrap | None = field(
        default=None,
        metadata={
            "name": "relatedWorksWrap",
            "type": "Element",
        },
    )
