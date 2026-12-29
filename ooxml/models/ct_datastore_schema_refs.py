from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_datastore_schema_ref import CtDatastoreSchemaRef

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
)


@dataclass(kw_only=True)
class CtDatastoreSchemaRefs:
    class Meta:
        name = "CT_DatastoreSchemaRefs"

    schema_ref: list[CtDatastoreSchemaRef] = field(
        default_factory=list,
        metadata={
            "name": "schemaRef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/customXml",
        },
    )
