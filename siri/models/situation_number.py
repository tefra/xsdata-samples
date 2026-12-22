from __future__ import annotations

from dataclasses import dataclass

from siri.models.entry_qualifier_structure import EntryQualifierStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationNumber(EntryQualifierStructure):
    """
    Identifier of SITUATION within a Participant.

    Exclude versionr.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
