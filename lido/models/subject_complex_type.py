from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.actor_set_complex_type import ActorSetComplexType
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.date_set_complex_type import DateSetComplexType
from lido.models.event_set_complex_type import EventSetComplexType
from lido.models.object_set_complex_type import ObjectSetComplexType
from lido.models.place_set_complex_type import PlaceSetComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class SubjectComplexType:
    """
    Defines a set of subject indexing information.

    :ivar extent_subject: An index element specifying the part of the
        object/work to which the respective subject term or terms apply,
        when there are multiple subjects.

        Examples may include side A, side B, recto, verso.

        - ab: Extent Subject
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#extentSubject">Extent
        Subject</ns0:ref>
    :ivar subject_concept: An index element for the subject matter of
        the object/work expressed by generic concepts. May include
        concepts to describe iconographical themes, literary topics, or
        the material world. References to individual entities, for
        instance actors or places, are indicated in the respective
        sub-elements.

        Repeated for each single or typed subject concept referred to by
        the object/work in focus.

        - ab: Subject Concept
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#subjectConcept">Subject
        Concept</ns0:ref>
    :ivar subject_actor: A set of display and index elements for a
        person, or a group of persons, depicted by an object/work, or
        what it is about.

        Repeated if there are multiple actors.

        - ab: Subject Actor
        - ab: Controlled terminology

        Linked open authority file for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#subjectActor">Subject
        Actor</ns0:ref>
    :ivar subject_date: A set of display and index elements for the date
        or range of dates referred to by an object/work, or what it is
        about.

        Repeated if there are multiple dates.

        - ab: Subject Date
        - ab: Controlled format
    :ivar subject_event: A set of display and index elements for an
        event depicted by the object/work in focus, or what it is about.

        Repeated if there are multiple events.

        - ab: Subject Event
        - ab: Controlled terminology

        Linked open authority file for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#subjectEvent">Subject
        Event</ns0:ref>
    :ivar subject_place: A set of display and index elements for a place
        depicted by the object/work in focus, or what it is about.

        Repeated if there are multiple places.

        Subject Place
    :ivar subject_object: A set of display and index elements for an
        object depicted by the object/work in focus, or what it is
        about. The object may be, for instance, a particular building,
        like the Hagia Sophia, or an individual work of art, such as a
        watercolor painting showing a View of the Hagia Sophia in
        Constantinople.

        Note that Subject Object does not relate to generic concepts,
        but to individual entities only.

        Repeated if there are multiple objects.

        - ab: Subject Object
        - ab: Controlled terminology

        Linked open authority file for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#subjectObject">Subject
        Object</ns0:ref>
    :ivar type_value: An attribute for the kind of subject information,
        whether it is, for instance, a description of a generic subject,
        an identification of a named individual, or an interpretation of
        the theme.

        <ns0:ab xmlns:ns0="http://www.tei-c.org/ns/1.0"
        type="dataValues"/>
    """

    class Meta:
        name = "subjectComplexType"

    extent_subject: list[ConceptMixedComplexType] = field(
        default_factory=list,
        metadata={
            "name": "extentSubject",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject_concept: list[SubjectComplexType.SubjectConcept] = field(
        default_factory=list,
        metadata={
            "name": "subjectConcept",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject_actor: list[SubjectComplexType.SubjectActor] = field(
        default_factory=list,
        metadata={
            "name": "subjectActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject_date: list[SubjectComplexType.SubjectDate] = field(
        default_factory=list,
        metadata={
            "name": "subjectDate",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject_event: list[SubjectComplexType.SubjectEvent] = field(
        default_factory=list,
        metadata={
            "name": "subjectEvent",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject_place: list[SubjectComplexType.SubjectPlace] = field(
        default_factory=list,
        metadata={
            "name": "subjectPlace",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject_object: list[SubjectComplexType.SubjectObject] = field(
        default_factory=list,
        metadata={
            "name": "subjectObject",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class SubjectConcept(ConceptComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class SubjectActor(ActorSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class SubjectDate(DateSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class SubjectEvent(EventSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class SubjectPlace(PlaceSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class SubjectObject(ObjectSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
