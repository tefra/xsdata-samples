from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_complex_type import ConceptComplexType
from lido.models.object_set_complex_type import ObjectSetComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RelatedWorkSetComplexType:
    """
    Defines information about an object or work, or a group of objects or
    works related to the object/work in focus.

    :ivar display_related_work: A display element for the description of
        the related object or work, corresponding to the subsequent
        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#relatedWork">Related Work</ns0:ref> element, including
        identifying information about the object and, possibly,
        information about the kind of the relation.

        Repeated for language variants only.

        - ab: Display Related Work
        - ab: Free text
    :ivar related_work:

        - ab: A wrapper for display and reference elements of an object
          or work related to the object/work in focus.
        - ab: Related Work
    :ivar related_work_rel_type:

        - ab: An index element for the kind of relationship between the
          object/work in focus and the related object or work.
        - ab: For implementation of the data, note that relationships
          are conceptually reciprocal, but the Relationship Type is
          often different on either side of the relationship (e.g. one
          work is part of a second work, but from the point of view of
          the second record, the first work is the larger context for
          the second work). Whether or not relationships are physically
          reciprocal as implemented in systems is a local decision.
        - ab: Related Work Relationship Type
        - ab: Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#relatedWorkRelType">Related
        Work Relationship Type</ns0:ref>
    :ivar source_related_work_set:

        - ab: A text element identifying the source of information about
          the relationship or the type of relationship between the
          entity in focus and the related entity. Whenever possible, a
          published source should be given.
        - ab: Source Related Work Set
        - ab: Free text
    """

    class Meta:
        name = "relatedWorkSetComplexType"

    display_related_work: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayRelatedWork",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    related_work: ObjectSetComplexType | None = field(
        default=None,
        metadata={
            "name": "relatedWork",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    related_work_rel_type: ConceptComplexType | None = field(
        default=None,
        metadata={
            "name": "relatedWorkRelType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    source_related_work_set: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "sourceRelatedWorkSet",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
