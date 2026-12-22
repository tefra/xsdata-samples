from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_simple_ref_structure import (
    SituationSimpleRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationSimpleRef(SituationSimpleRefStructure):
    """
    Reference to a SITUATION associated with the element.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
