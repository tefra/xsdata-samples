from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.event_set_complex_type import EventSetComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class EventWrap:
    """
    - ab: A wrapper for event sets.
    - ab: Event Wrapper

    :ivar event_set: A set of display and index elements for an event
        the object/work participated in or was present at.

        Repeated if there is more than one event.

        Event Set
    :ivar most_notable_event:
    """

    class Meta:
        name = "eventWrap"
        namespace = "http://www.lido-schema.org"

    event_set: list[EventWrap.EventSet] = field(
        default_factory=list,
        metadata={
            "name": "eventSet",
            "type": "Element",
        },
    )
    most_notable_event: int | None = field(
        default=None,
        metadata={
            "name": "mostNotableEvent",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class EventSet(EventSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        most_notable_event: int | None = field(
            default=None,
            metadata={
                "name": "mostNotableEvent",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
