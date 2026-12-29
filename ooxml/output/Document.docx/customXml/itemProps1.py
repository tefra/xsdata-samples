from ooxml.models.ct_datastore_schema_ref import CtDatastoreSchemaRef
from ooxml.models.ct_datastore_schema_refs import CtDatastoreSchemaRefs
from ooxml.models.datastore_item import DatastoreItem


obj = DatastoreItem(
    schema_refs=CtDatastoreSchemaRefs(
        schema_ref=[
            CtDatastoreSchemaRef(
                uri='http://schemas.microsoft.com/office/2006/coverPageProps'
            ),
        ]
    ),
    item_id='{55AF091B-3C7A-41E3-B477-F2FDAA23CFDA}'
)
