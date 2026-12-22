from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceNotAvailableErrorStructure(ErrorCodeStructure):
    """
    Type for Service Not Available error.

    :ivar expected_restart_time: Expected time for reavailability of
        service. (since SIRI 2.0)
    """

    expected_restart_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedRestartTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
