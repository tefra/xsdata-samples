from ooxml.models.ct_datastore_schema_ref import CtDatastoreSchemaRef
from ooxml.models.ct_datastore_schema_refs import CtDatastoreSchemaRefs
from ooxml.models.datastore_item import DatastoreItem


obj = DatastoreItem(
    schema_refs=CtDatastoreSchemaRefs(
        schema_ref=[
            CtDatastoreSchemaRef(
                uri='http://schemas.microsoft.com/office/2009/outspace/metadata'
            ),
        ]
    ),
    item_id='{A3FF9F3A-DCFF-413E-B66C-29181961331A}'
)
