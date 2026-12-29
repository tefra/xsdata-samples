from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class CommunicationsTransportMethodEnumeration(StrEnum):
    """
    Enumeration of communications transport method usage.
    """

    HTTP_POST = "httpPost"
    OTHER = "other"
    WSDL_SOAP = "wsdlSoap"
    WSDL_SOAP_DOCUMENT_LITERAL = "wsdlSoapDocumentLiteral"
    HTTP_URL_JSON = "httpUrlJSON"
    HTTP_URL_PROTO_BUFFERS = "httpUrlProtoBuffers"
