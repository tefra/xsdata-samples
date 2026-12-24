from __future__ import annotations

from ihe.models.document_consumer_query_port_type_document_consumer_registry_stored_query_deferred_results_input import (
    DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsInput,
)
from ihe.models.document_consumer_query_port_type_document_consumer_registry_stored_query_deferred_results_output import (
    DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResults:
    style = "document"
    location = "http://servicelocation/DocumentConsumerQuery_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2019:RegistryStoredQueryDeferredResults"
    input = DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsInput
    output = DocumentConsumerQueryPortTypeDocumentConsumerRegistryStoredQueryDeferredResultsOutput
