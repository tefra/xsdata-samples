from __future__ import annotations

from dataclasses import dataclass

from siri.models.annotated_line_structure import AnnotatedLineStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedLineRef(AnnotatedLineStructure):
    """
    Information about LINEs covered by server.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
