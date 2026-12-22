from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.mir_report_retrieve_req import MirReportRetrieveReq

__NAMESPACE__ = "http://www.travelport.com/service/util_v52_0"


@dataclass(kw_only=True)
class ReportRetrievePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: ReportRetrievePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: ReportRetrievePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        mir_report_retrieve_req: MirReportRetrieveReq = field(
            metadata={
                "name": "MirReportRetrieveReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/util_v52_0",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
