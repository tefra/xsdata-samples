from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.session_context import SessionContext
from travelport.models.supported_versions import SupportedVersions
from travelport.models.universal_record_retrieve_req import (
    UniversalRecordRetrieveReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/universal_v52_0"


@dataclass(kw_only=True)
class UniversalRecordRetrieveServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: UniversalRecordRetrieveServicePortTypeServiceInput.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: UniversalRecordRetrieveServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Header:
        session_context: SessionContext = field(
            metadata={
                "name": "SessionContext",
                "type": "Element",
                "namespace": "http://www.travelport.com/soa/common/security/SessionContext_v1",
            }
        )
        supported_versions: SupportedVersions = field(
            metadata={
                "name": "SupportedVersions",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/universal_v52_0",
            }
        )

    @dataclass(kw_only=True)
    class Body:
        universal_record_retrieve_req: UniversalRecordRetrieveReq = field(
            metadata={
                "name": "UniversalRecordRetrieveReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/universal_v52_0",
            }
        )
