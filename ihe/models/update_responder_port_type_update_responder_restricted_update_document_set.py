from __future__ import annotations

from ihe.models.update_responder_port_type_update_responder_restricted_update_document_set_input import (
    UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetInput,
)
from ihe.models.update_responder_port_type_update_responder_restricted_update_document_set_output import (
    UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSet:
    style = "document"
    location = "http://servicelocation/UpdateResponder_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2018:RestrictedUpdateDocumentSet"
    input = (
        UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetInput
    )
    output = (
        UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetOutput
    )
