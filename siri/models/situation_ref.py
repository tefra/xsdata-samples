from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_ref_structure import SituationRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationRef(SituationRefStructure):
    """
    Reference to a SITUATION associated with the element.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
