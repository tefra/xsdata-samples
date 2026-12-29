from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_datastore_item import CtDatastoreItem

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
)


@dataclass(kw_only=True)
class DatastoreItem(CtDatastoreItem):
    class Meta:
        name = "datastoreItem"
        namespace = (
            "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
        )
