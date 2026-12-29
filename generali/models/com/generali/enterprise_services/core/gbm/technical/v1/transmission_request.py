from __future__ import annotations

from dataclasses import dataclass

from generali.models.com.generali.enterprise_services.core.gbm.technical.v1.transmission_request_type import (
    TransmissionRequestType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbm/technical/v1"


@dataclass(kw_only=True)
class TransmissionRequest(TransmissionRequestType):
    """
    The definition of the request message that supports retrieval of a
    agreement.
    """

    class Meta:
        namespace = (
            "http://generali.com/enterprise-services/core/gbm/technical/v1"
        )
