from __future__ import annotations

from ihe.models.update_responder_binding_soap12_update_responder_restricted_update_document_set_input import (
    UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetInput,
)
from ihe.models.update_responder_binding_soap12_update_responder_restricted_update_document_set_output import (
    UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetOutput,
)

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


class UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSet:
    style = "document"
    location = "http://servicelocation/UpdateResponder_Service"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:ihe:iti:2018:RestrictedUpdateDocumentSet"
    soap_action_required = "false"
    input = UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetInput
    output = UpdateResponderBindingSoap12UpdateResponderRestrictedUpdateDocumentSetOutput
