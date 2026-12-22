from __future__ import annotations

from dataclasses import dataclass

from siri.models.line_ref_structure import LineRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LineRef(LineRefStructure):
    """
    Reference to a LINE.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
