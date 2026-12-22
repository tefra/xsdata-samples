from __future__ import annotations

from dataclasses import dataclass

from siri.models.annotated_connection_link_structure import (
    AnnotatedConnectionLinkStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedConnectionLinkRef(AnnotatedConnectionLinkStructure):
    """
    SCHEDULED CONNECTION LINK definition.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
