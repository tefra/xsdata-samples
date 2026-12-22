from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.action_data_structure import ActionDataStructure
from siri.models.closed_timestamp_range_structure import (
    ClosedTimestampRangeStructure,
)
from siri.models.consequence_ref_structure import ConsequenceRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.simple_action_structure import SimpleActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ParameterisedActionStructure(SimpleActionStructure):
    """
    Type for parameterised, i.e. user definable, actions.

    :ivar description: Description of action.
    :ivar keywords: A whitespace-separated list of arbitrary application
        specific classifiers, tags or message categories for filtering
        or display, for example as icons on a situation map. Overwrites
        Keywords on PtSituationElement level (in the context of this
        action).
    :ivar action_data: Data associated with action.
    :ivar publication_ref: Unique identifier of the Published Action,
        intended to facilitate its tracking by data consumers. IMPORTANT
        NOTE: In SIRI v3.0, chances are high that the element will
        differ and/or be restructured though the functionality will not
        change.
    :ivar publication_window: Defines a number of publication windows.
        When not sent, then the publication windows of higher level are
        valid. Can be overwritten by deeper level.
    :ivar consequence_ref: Refers to the unique identifier of one or
        several Consequences that triggered this Action. The
        ConsequenceRef should remain unique during the lifecycle of the
        ActionData. IMPORTANT NOTE: In SIRI v3.0, chances are high that
        the element will differ and/or be restructured though the
        functionality will not change.
    """

    description: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    keywords: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Keywords",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "tokens": True,
        },
    )
    action_data: list[ActionDataStructure] = field(
        default_factory=list,
        metadata={
            "name": "ActionData",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    publication_ref: str | None = field(
        default=None,
        metadata={
            "name": "PublicationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    publication_window: list[ClosedTimestampRangeStructure] = field(
        default_factory=list,
        metadata={
            "name": "PublicationWindow",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    consequence_ref: list[ConsequenceRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "ConsequenceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
