from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.affects_scope_structure import AffectsScopeStructure
from siri.models.content_uri_structure import ContentUriStructure
from siri.models.prompt_type import PromptType
from siri.models.scope_type_enumeration import ScopeTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ActionDataStructure:
    """
    Type for list of SITUATIONs.

    :ivar name: Name of action data Element.
    :ivar type_value: Data type of action data.
    :ivar value: Value for action.
    :ivar prompt: Display prompt for presenting action to user.
        (Unbounded since SIRI 2.0). Possibility to add attributes on the
        type of prompt and its language. There must be only one
        instantiation of any given combination between PromptType and
        lang (i.e., only one content for a plain text in English, one
        content for plain text in French, one for plain text in German,
        etc.)(+v2.3)
    :ivar url: Direct link to the content to be published or broadcasted
        as is (e.g., pre-recorded message, image, video, etc.). There
        must be only one instantiation of a any given combination
        between contentType and lang (i.e., only one content for a plain
        text in English, one content for plain text in French, one for
        plain text in German, etc.)(+v2.3)
    :ivar repeat: Indicates if the action data element should be
        repeated or not. Default is 'true'. +v2.3
    :ivar repeat_interval: Specifies the time interval at which the
        action data element should be repeated. +v2.3
    :ivar publish_at_scope: Defines the information area where the
        action has to be published.
    """

    name: str | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    type_value: str = field(
        metadata={
            "name": "Type",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    value: list[object] = field(
        default_factory=list,
        metadata={
            "name": "Value",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    prompt: list[PromptType] = field(
        default_factory=list,
        metadata={
            "name": "Prompt",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    url: list[ContentUriStructure] = field(
        default_factory=list,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    repeat: bool | None = field(
        default=None,
        metadata={
            "name": "Repeat",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    repeat_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "RepeatInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    publish_at_scope: ActionDataStructure.PublishAtScope | None = field(
        default=None,
        metadata={
            "name": "PublishAtScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class PublishAtScope:
        scope_type: ScopeTypeEnumeration | None = field(
            default=None,
            metadata={
                "name": "ScopeType",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        affects: AffectsScopeStructure = field(
            metadata={
                "name": "Affects",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            }
        )
