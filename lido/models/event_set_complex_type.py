from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.actor_in_role_set_complex_type import (
    ActorInRoleSetComplexType,
)
from lido.models.appellation_complex_type import AppellationComplexType
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.date_set_complex_type import DateSetComplexType
from lido.models.descriptive_note_complex_type import (
    DescriptiveNoteComplexType,
)
from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.materials_tech_set_complex_type import (
    MaterialsTechSetComplexType,
)
from lido.models.object_measurements_set_complex_type import (
    ObjectMeasurementsSetComplexType,
)
from lido.models.object_set_complex_type import ObjectSetComplexType
from lido.models.place_set_complex_type import PlaceSetComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class EventSetComplexType:
    """
    Defines display and index elements for one event the object/work in
    focus participated in or was present at.

    :ivar display_event: A display element for an event, corresponding
        to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#event">Event</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Event
        - ab: Free text
    :ivar event: A wrapper for information about the event the
        object/work participated in or was present at, for example, its
        creation or acquisition.

        Includes identifying, descriptive and indexing elements
        associated with the event in focus, covering actor and/or date
        information.

        Event
    """

    class Meta:
        name = "eventSetComplexType"

    display_event: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayEvent",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event: EventComplexType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )


@dataclass(kw_only=True)
class RelatedEventSetComplexType:
    """
    Defines information about an event related to the event in focus.

    :ivar related_event:

        - ab: A wrapper for display and index elements for one event
          related to the event in focus.
        - ab: Related Event
    :ivar related_event_rel_type:

        - ab: An index element for the kind of relationship between the
          event in focus and the related event.
        - ab: For implementation of the data, note that relationships
          are conceptually reciprocal, but the Relationship Type is
          often different on either side of the relationship.
        - ab: Related Event Relationship Type
        - ab: Controlled Terminology
    """

    class Meta:
        name = "relatedEventSetComplexType"

    related_event: EventSetComplexType | None = field(
        default=None,
        metadata={
            "name": "relatedEvent",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    related_event_rel_type: ConceptComplexType | None = field(
        default=None,
        metadata={
            "name": "relatedEventRelType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )


@dataclass(kw_only=True)
class EventComplexType:
    """
    Defines information about one event associated with the object/work in
    focus.

    :ivar event_id: An identifier for the event.

        Repeatable for identifiers from different authority files or
        other sources. The recommended method, however, is to reference
        equivalent resources using the <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.w3.org/TR/owl-ref/#sameAs-def">owl:sameAs</ns0:ref>
        property, stating that two or more URIs identify the same
        individual entity.

        Event Identifier
    :ivar w3_org_2002_07_owl_element:
    :ivar event_type:

        - ab: An index element for the particular kind of event the
          object/work participated in or was present at.
        - ab: Event Type
        - ab: Controlled terminology

        LIDO Terminology for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#eventType">Event
        Type</ns0:ref>
    :ivar role_in_event:

        - ab: An index element for the role played by the described
          entity within the event in focus.
        - ab: Role in Event
        - ab: Controlled terminology

        Linked open vocabuary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#roleInEvent">Role
        in Event</ns0:ref>
    :ivar event_name:

        - ab: A text element for the event as an individual entity, such
          as a title or a proper name.
        - ab: Event Name
    :ivar event_actor: A set of display and index elements for an actor
        participating in or being present at the event, including role
        information.

        Repeated if multiple actors are involved in the event.

        Event Actor
    :ivar culture: An index element for the cultural context from which
        the object/work in focus originated.

        Used if the creator or producer is unknown, or if the cultural
        context is of particular interest.

        Examples may include the name of a culture, a nation, or an
        ethnic group.

        - ab: Culture
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#culture">Culture</ns0:ref>
    :ivar event_date:

        - ab: A wrapper for structured information about the date or
          range of dates the event in focus took place.
        - ab: Event Date
    :ivar period_name: An index element for the period in which the
        event happened, comprising information about geologic time
        scale, archaelogical, historical, or artistic period, style, or
        art movement, whose characteristics are represented by the
        object or work.

        Note that "Period/Style" corresponds to "Style" in CDWA as
        shorthand for <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.getty.edu/research/publications/electronic_publications/cdwa/17styles.html">Style/Period/Group/Movement/Dynasty</ns0:ref>.

        Examples may be Neolithic for a period, Impressionist for a
        style, or Cubism for a movement.

        - ab: Period/Style
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#periodName">Period/Style</ns0:ref>
    :ivar event_place:

        - ab: A set of structured information indicating the place or
          location where an object/work was associated with a particular
          event.
        - ab: Event Place
        - ab: Controlled terminology

        Linked open authority file for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#eventPlace">Event
        Place</ns0:ref>
    :ivar event_method: An index element for the method by which the
        event is or was carried out.

        Examples may include an acquisition method or a field collection
        method.

        - ab: Event Method
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#eventMethod">Event
        Method</ns0:ref>
    :ivar event_materials_tech: A set of structured information
        indicating the materials or techniques involved in the event in
        focus, such as a material used for the creation or modification
        of the object/work.

        May include also materials and techniques involved in an
        excavation event.

        Event Materials/Techniques
    :ivar event_object_measurements: A set of structured information
        indicating the dimensions, or other measurements, of the
        object/work with respect to the event in focus.

        Note that the term measurements here refers to the result of
        measuring, such as the decreased dimensions after the removal of
        a part.

        Event Measurements
    :ivar thing_present: A set of structured information for a related
        object or work that is or was present at the event in focus.

        Repeated if there are multiple related objects or works.

        Thing Present
    :ivar related_event_set:

        - ab: A set of structured information about an event related to
          the event in focus, indicating the type of relationship where
          applicable.
        - ab: Related Event Set
    :ivar event_description_set: A set of descriptive information about
        the event, including description identifier, descriptive note
        and source of the description.

        Repeated if there is more than one descriptive note.

        Event Description Set
    """

    class Meta:
        name = "eventComplexType"

    event_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "eventID",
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
    event_type: ConceptComplexType = field(
        metadata={
            "name": "eventType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        }
    )
    role_in_event: list[ConceptComplexType] = field(
        default_factory=list,
        metadata={
            "name": "roleInEvent",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_name: list[AppellationComplexType] = field(
        default_factory=list,
        metadata={
            "name": "eventName",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_actor: list[EventComplexType.EventActor] = field(
        default_factory=list,
        metadata={
            "name": "eventActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    culture: list[EventComplexType.Culture] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_date: DateSetComplexType | None = field(
        default=None,
        metadata={
            "name": "eventDate",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    period_name: list[EventComplexType.PeriodName] = field(
        default_factory=list,
        metadata={
            "name": "periodName",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_place: list[EventComplexType.EventPlace] = field(
        default_factory=list,
        metadata={
            "name": "eventPlace",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_method: list[EventComplexType.EventMethod] = field(
        default_factory=list,
        metadata={
            "name": "eventMethod",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_materials_tech: list[EventComplexType.EventMaterialsTech] = field(
        default_factory=list,
        metadata={
            "name": "eventMaterialsTech",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_object_measurements: list[
        EventComplexType.EventObjectMeasurements
    ] = field(
        default_factory=list,
        metadata={
            "name": "eventObjectMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    thing_present: list[EventComplexType.ThingPresent] = field(
        default_factory=list,
        metadata={
            "name": "thingPresent",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    related_event_set: list[EventComplexType.RelatedEventSet] = field(
        default_factory=list,
        metadata={
            "name": "relatedEventSet",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    event_description_set: list[DescriptiveNoteComplexType] = field(
        default_factory=list,
        metadata={
            "name": "eventDescriptionSet",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class EventActor(ActorInRoleSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class Culture(ConceptComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class PeriodName(ConceptComplexType):
        """
        :ivar type_value:

            - ab: An attribute for the particular kind of period
              information, whether it refers to, for instance, artistic
              styles, historical periods, or art movements.
            - ab: Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#periodName_type">Type
            of Period/Style</ns0:ref>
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

    @dataclass(kw_only=True)
    class EventPlace(PlaceSetComplexType):
        """
        :ivar type_value: An attribute typifying the place according to
            its role or function in the context of an event, whether it
            is, for instance, a place of discovery or a point of
            destination.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#eventPlace_type">Type
            of Event Place</ns0:ref>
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

    @dataclass(kw_only=True)
    class EventMethod(ConceptComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class EventMaterialsTech(MaterialsTechSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class EventObjectMeasurements(ObjectMeasurementsSetComplexType):
        """
        :ivar type_value: An attribute indicating whether the
            measurements given are straight properties of the object in
            question or requirements for handling the object, such as
            maximum temperature variation.

            Note that this type attribute is primarily intended for use
            in application profiles.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#objectMeasurementsSet_type">Type
            of Object Measurements Set</ns0:ref>
        :ivar measurements_group:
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
        measurements_group: str | None = field(
            default=None,
            metadata={
                "name": "measurementsGroup",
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

    @dataclass(kw_only=True)
    class ThingPresent(ObjectSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class RelatedEventSet(RelatedEventSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
