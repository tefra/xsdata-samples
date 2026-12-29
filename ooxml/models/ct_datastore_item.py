from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_datastore_schema_refs import CtDatastoreSchemaRefs

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
)


@dataclass(kw_only=True)
class CtDatastoreItem:
    class Meta:
        name = "CT_DatastoreItem"

    schema_refs: CtDatastoreSchemaRefs | None = field(
        default=None,
        metadata={
            "name": "schemaRefs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/customXml",
        },
    )
    item_id: str = field(
        metadata={
            "name": "itemID",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/customXml",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
