from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_full_ref_structure import SituationFullRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationFullRef(SituationFullRefStructure):
    """
    Reference to a SITUATION.

    Elements are retained as atomic elements.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
