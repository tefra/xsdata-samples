from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_alt_chunk_pr import CtAltChunkPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtAltChunk:
    class Meta:
        name = "CT_AltChunk"

    alt_chunk_pr: CtAltChunkPr | None = field(
        default=None,
        metadata={
            "name": "altChunkPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
