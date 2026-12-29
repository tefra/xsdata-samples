from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StairEndStructure:
    """
    End of Flight of stairs.

    Attributes:
        continuing_handrail: Whether there is a handrail that continues
            from previous section.
        textured_surface: Whether there is a textured ground surface.
        visual_contrast: Whether there is a colour contrast.
    """

    continuing_handrail: bool | None = field(
        default=None,
        metadata={
            "name": "ContinuingHandrail",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    textured_surface: bool | None = field(
        default=None,
        metadata={
            "name": "TexturedSurface",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    visual_contrast: bool | None = field(
        default=None,
        metadata={
            "name": "VisualContrast",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
