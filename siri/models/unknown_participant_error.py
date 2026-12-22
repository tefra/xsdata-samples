from __future__ import annotations

from dataclasses import dataclass

from siri.models.unknown_participant_error_structure import (
    UnknownParticipantErrorStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownParticipantError(UnknownParticipantErrorStructure):
    """
    Error: Recipient for a message to be distributed is unknown. (since
    SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
