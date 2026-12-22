from __future__ import annotations

from dataclasses import dataclass

from siri.models.consequence_ref_structure import ConsequenceRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConsequenceRef(ConsequenceRefStructure):
    """
    Reference to a Consequence associated with the element.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
