from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.actor_complex_type import ActorComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ActorSetComplexType:
    """
    Defines display and index elements for an actor.

    :ivar display_actor: A display element for an actor, corresponding
        to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#actor_actorSetComplexType">Actor</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Actor
        - ab: Free text
    :ivar actor:

        - ab: A wrapper for identifying and indexing information about
          an actor with role statement.
        - ab: Actor
    """

    class Meta:
        name = "actorSetComplexType"

    display_actor: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayActor",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    actor: ActorComplexType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
