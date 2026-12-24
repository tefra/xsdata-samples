from __future__ import annotations

from ihe.models.document_consumer_retrieve_port_type_document_consumer_retrieve_document_set_deferred_results_input import (
    DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsInput,
)
from ihe.models.document_consumer_retrieve_port_type_document_consumer_retrieve_document_set_deferred_results_output import (
    DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResults:
    style = "document"
    location = "http://servicelocation/DocumentConsumerRetrieve_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2019:RetrieveDocumentSetDeferredResults"
    input = DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsInput
    output = DocumentConsumerRetrievePortTypeDocumentConsumerRetrieveDocumentSetDeferredResultsOutput
