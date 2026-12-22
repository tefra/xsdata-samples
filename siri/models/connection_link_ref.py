from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinkRef(ConnectionLinkRefStructure):
    """
    Reference to a CONNECTION link.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
