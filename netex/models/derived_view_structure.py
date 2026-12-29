from __future__ import annotations

from dataclasses import dataclass, field

from .branding_ref import BrandingRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DerivedViewStructure:
    """
    Type for MANAGED OBJECT VIEW.

    Attributes:
        branding_ref:
        id: Identifier of Object of which this is a view.
    """

    branding_ref: BrandingRef | None = field(
        default=None,
        metadata={
            "name": "BrandingRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
