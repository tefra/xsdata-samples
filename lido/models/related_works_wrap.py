from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.related_work_set_complex_type import RelatedWorkSetComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RelatedWorksWrap:
    """
    - ab: A wrapper for information about an object or work related to the
      object/work in focus.
    - ab: Related Works Wrapper

    :ivar related_work_set: A set of structured information about an
        object or work, or a group of objects or works related to the
        object/work in focus, including the kind of relationship between
        them. May include bibliographic objects in which the object/work
        is documented or mentioned.

        Repeated if there is more than one object or work, or more than
        one group of objects or works referred to.

        Related Work Set
    """

    class Meta:
        name = "relatedWorksWrap"
        namespace = "http://www.lido-schema.org"

    related_work_set: list[RelatedWorksWrap.RelatedWorkSet] = field(
        default_factory=list,
        metadata={
            "name": "relatedWorkSet",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class RelatedWorkSet(RelatedWorkSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
