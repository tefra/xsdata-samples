from __future__ import annotations

from dataclasses import dataclass, field

from .security_list_version_structure import SecurityListVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SecurityList(SecurityListVersionStructure):
    """
    A list of items whose status is to be accepted or denied for a process
    such as purchase or validation.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
