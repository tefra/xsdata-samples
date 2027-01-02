from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.actor_in_role_complex_type import ActorInRoleComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ActorInRoleSetComplexType:
    """
    Defines display and index elements for an actor with role information.

    :ivar display_actor_in_role: A display element for an actor and the
        specific role or activity performed by the actor, corresponding
        to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#actorInRole">Actor in Role</ns0:ref> element.

        May include name and brief biographical information on the
        actor.

        Repeated for language variants only.

        - ab: Display Actor in Role
        - ab: Free text
    :ivar actor_in_role: A wrapper for information about an actor and
        the role or activity performed by this actor in context of the
        event.

        Includes information about attribution and extent, where
        applicable.

        Actor in Role
    """

    class Meta:
        name = "actorInRoleSetComplexType"

    display_actor_in_role: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayActorInRole",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    actor_in_role: ActorInRoleComplexType | None = field(
        default=None,
        metadata={
            "name": "actorInRole",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
