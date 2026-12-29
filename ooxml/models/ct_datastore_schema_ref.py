from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
)


@dataclass(kw_only=True)
class CtDatastoreSchemaRef:
    class Meta:
        name = "CT_DatastoreSchemaRef"

    uri: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/customXml",
        }
    )
