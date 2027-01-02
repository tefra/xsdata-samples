from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.appellation_complex_type import AppellationComplexType
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.date_complex_type import DateComplexType
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.place_complex_type import PlaceComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ActorComplexType:
    """
    Defines identifying and indexing information about an actor.

    :ivar actor_id: An identifier for the actor.

        Repeatable for identifiers from different authority files or
        other sources. The recommended method, however, is to reference
        equivalent resources using the <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.w3.org/TR/owl-ref/#sameAs-def">owl:sameAs</ns0:ref>
        property, stating that two or more URIs identify the same
        individual entity.

        Actor Identifier
    :ivar w3_org_2002_07_owl_element:
    :ivar name_actor_set: A set of one or more names for an actor and
        the source from where it is taken. Comprises the proper name,
        further appellations, pseudonyms, or other designations by which
        an individual person or a group of persons, such as an
        organization or a family is known.

        Repeated to record different sources for multiple appellations.

        Indicates names, appellations or other identifiers assigned to a
        person or a group of persons, such as an organization or a
        family.

        Name Actor Set
    :ivar nationality_actor:

        - ab: An index element for the national, geopolitical, cultural,
          or ethnic origin or affiliation of the actor.
        - ab: Nationality Actor
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#nationalityActor">Nationality
        Actor</ns0:ref>
    :ivar vital_dates_actor: <ns0:ab
        xmlns:ns0="http://www.tei-c.org/ns/1.0" type="description">A set
        of structured information about the date of birth and death of a
        <em>person</em>, where applicable; or date of formation and
        dissolution of a <em>group of persons</em>,
        respectively.</ns0:ab> <ns0:ab
        xmlns:ns0="http://www.tei-c.org/ns/1.0" type="label">Vital Dates
        Actor</ns0:ab> <ns0:ab xmlns:ns0="http://www.tei-c.org/ns/1.0"
        type="dataValues">Controlled format</ns0:ab> <ns0:ab
        xmlns:ns0="http://www.tei-c.org/ns/1.0" type="recommendation">
        <ns0:ref
        target="https://www.iso.org/iso-8601-date-and-time-format.html">ISO
        8601: Representation of dates and times</ns0:ref>.</ns0:ab>.
    :ivar vital_place_actor: An index element for the place where the
        person was born, died, or is or was active, where applicable; or
        the location where a group of persons was formed, dissolved or
        is or was active, respectively.

        If the place is in dispute, omit the place.

        - ab: Vital Place Actor
        - ab: Controlled terminology

        Linked open authority file for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#place">Place</ns0:ref>
    :ivar gender_actor: An index element for the sex assigned at birth
        or the gender identity of an actor; most often female or male.
        Usually not applicable to a group of persons.

        - ab: Gender Actor
        - ab: Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#genderActor">Gender
        Actor</ns0:ref>
    :ivar type_value: An attribute indicating whether the actor is an
        individual person or a group of persons, such as a an
        organization or a family.

        Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#actor_type">Type
        of Actor</ns0:ref>
    """

    class Meta:
        name = "actorComplexType"

    actor_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "actorID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    w3_org_2002_07_owl_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "http://www.w3.org/2002/07/owl#",
            "process_contents": "skip",
        },
    )
    name_actor_set: list[AppellationComplexType] = field(
        default_factory=list,
        metadata={
            "name": "nameActorSet",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    nationality_actor: list[ActorComplexType.NationalityActor] = field(
        default_factory=list,
        metadata={
            "name": "nationalityActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    vital_dates_actor: list[ActorComplexType.VitalDatesActor] = field(
        default_factory=list,
        metadata={
            "name": "vitalDatesActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    vital_place_actor: list[ActorComplexType.VitalPlaceActor] = field(
        default_factory=list,
        metadata={
            "name": "vitalPlaceActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    gender_actor: list[ActorComplexType.GenderActor] = field(
        default_factory=list,
        metadata={
            "name": "genderActor",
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
    class NationalityActor(ConceptComplexType):
        """
        :ivar sortorder:
        :ivar type_value:

            - ab: An attribute designating the particular kind of actor
              affiliation, such as to a country, culture, or an ethnic
              group.
            - ab: Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="terminology-recommendation.html#nationalityActor_type">Type
            of Nationality Actor</ns0:ref>
        """

        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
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
    class VitalDatesActor(DateComplexType):
        """
        :ivar type_value: An attribute for the kind of date with respect
            to the biography of a person, or the life cycle of a group
            of persons.

            Examples may include birth date, death date, or founding
            date, respectively.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#vitalDatesActor_type">Type
            of Vital Dates Actor</ns0:ref>
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class VitalPlaceActor(PlaceComplexType):
        """
        :ivar type_value: An attribute for the kind of place with
            respect to the biography of a person, or the life cycle of a
            group of persons. Examples may include birth place, death
            place, or founding place, respectively.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#vitalPlaceActor_type">Type
            of Vital Place Actor</ns0:ref>
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class GenderActor(ConceptMixedComplexType):
        """
        :ivar type_value: An attribute indicating whether the indexing
            term refers to either sex as a biological characteristic, or
            gender as a social or cultural distinction. If a distinction
            between sex or gender cannot be made or is not relevant, the
            (default) type attribute Sex or gender is suitable.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#genderActor_type">Type
            of Gender Actor</ns0:ref>
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
