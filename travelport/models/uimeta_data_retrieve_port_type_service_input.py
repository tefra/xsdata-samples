from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.session_context import SessionContext
from travelport.models.uimeta_data_retrieve_req import UimetaDataRetrieveReq

__NAMESPACE__ = "http://www.travelport.com/service/sharedUprofile_v20_0"


@dataclass(kw_only=True)
class UimetaDataRetrievePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: UimetaDataRetrievePortTypeServiceInput.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: UimetaDataRetrievePortTypeServiceInput.Body = field(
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

    @dataclass(kw_only=True)
    class Body:
        uimeta_data_retrieve_req: UimetaDataRetrieveReq = field(
            metadata={
                "name": "UIMetaDataRetrieveReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/sharedUprofile_v20_0",
            }
        )
