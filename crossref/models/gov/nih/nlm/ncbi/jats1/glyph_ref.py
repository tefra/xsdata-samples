from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ncbi.nlm.nih.gov/JATS1"


@dataclass(kw_only=True)
class GlyphRef:
    """
    <div> <h3>Glyph Reference For a Private Character</h3> </div>.
    """

    class Meta:
        name = "glyph-ref"
        namespace = "http://www.ncbi.nlm.nih.gov/JATS1"

    glyph_data: str | None = field(
        default=None,
        metadata={
            "name": "glyph-data",
            "type": "Attribute",
            "idref": True,
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    base: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
