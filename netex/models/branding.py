from __future__ import annotations

from dataclasses import dataclass, field

from .branding_version_structure import BrandingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Branding(BrandingVersionStructure):
    """
    An arbitrary marketing classification.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
