from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.blob import Blob

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
)


@dataclass(kw_only=True)
class CtDigSigBlob:
    class Meta:
        name = "CT_DigSigBlob"

    blob: Blob = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
        }
    )
