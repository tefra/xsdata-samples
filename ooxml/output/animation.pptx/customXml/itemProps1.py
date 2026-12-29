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
    item_id='{E25A5F8D-A13B-4362-B57F-B6CA4909FF2F}'
)
