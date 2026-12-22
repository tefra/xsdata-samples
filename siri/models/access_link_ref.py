from __future__ import annotations

from dataclasses import dataclass

from siri.models.access_link_ref_structure import AccessLinkRefStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AccessLinkRef(AccessLinkRefStructure):
    """
    Reference to an ACCESS link.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
