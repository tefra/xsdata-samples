from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.actor_complex_type import ActorComplexType
from lido.models.concept_complex_type import ConceptComplexType
from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ActorInRoleComplexType:
    """
    Defines actor information with role, attribution and extent, where
    applicable, related to the event the actor participated in or was
    present at.

    :ivar actor:

        - ab: A wrapper for identifying and indexing information about
          an actor with role statement.
        - ab: Actor
    :ivar role_actor: An index element for the role or activity
        performed by an actor in the context of the event in focus.

        Examples may include designer, painter, or publisher.

        - ab: Role Actor
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#roleActor">Role
        Actor</ns0:ref>
    :ivar attribution_qualifier_actor: An index element qualifying the
        attribution of an actor.

        Applicable when the attribution is uncertain or in dispute, when
        there is more than one actor, or when the attribution otherwise
        requires explanation.

        Examples may include attributed to, studio of, or style of.

        - ab: Attribution Qualifier Actor
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#attributionQualifierActor">Attribution
        Qualifier Actor</ns0:ref>
    :ivar extent_actor: An index element for the specific part of the
        object/work contributed by a particular actor in the respective
        event.

        Applicable if there is more than one actor.

        - ab: Extent Actor
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#extentActor">Extent
        Actor</ns0:ref>
    :ivar source_actor_in_role: A text element identifying the source of
        the provided information about an actor and the role or
        attribution of this actor related to the event in focus.

        Whenever possible, a published source should be given.

        - ab: Source Actor in Role
        - ab: Free text
    """

    class Meta:
        name = "actorInRoleComplexType"

    actor: ActorComplexType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        }
    )
    role_actor: list[ActorInRoleComplexType.RoleActor] = field(
        default_factory=list,
        metadata={
            "name": "roleActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    attribution_qualifier_actor: list[ConceptMixedComplexType] = field(
        default_factory=list,
        metadata={
            "name": "attributionQualifierActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    extent_actor: list[ConceptMixedComplexType] = field(
        default_factory=list,
        metadata={
            "name": "extentActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    source_actor_in_role: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "sourceActorInRole",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class RoleActor(ConceptComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
