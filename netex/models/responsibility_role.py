from __future__ import annotations

from dataclasses import dataclass, field

from .responsibility_role_version_structure import (
    ResponsibilityRoleVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilityRole(ResponsibilityRoleVersionStructure):
    """
    A particular role an ORGANISATION or an ORGANISATION PART is playing.
    +v1.1.

    Attributes:
        id: Identifier of RESPONSIBILITY SET.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
