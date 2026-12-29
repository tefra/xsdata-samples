from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbm.enterprise.agreement.v1.program_req_app_data_type import (
    ProgramReqAppDataType,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_gbmtype import (
    BaseGbmtype,
)
from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_gbotype import (
    BaseGbotype,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbm/enterprise/agreement/v1"
)


@dataclass(kw_only=True)
class GetProgramGbmrequestType(BaseGbmtype):
    """
    The definition of the message used to retrieve an agreement.
    """

    class Meta:
        name = "GetProgramGBMRequestType"

    app_data: ProgramReqAppDataType | None = field(
        default=None,
        metadata={
            "name": "AppData",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbm/enterprise/agreement/v1",
            "doc": (
                "A component of the GBM that allows application specific or "
                "pre-processing information to be added."
            ),
        },
    )
    program_gbo: BaseGbotype = field(
        metadata={
            "name": "ProgramGBO",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbm/enterprise/agreement/v1",
            "doc": "The business object to retrieve",
        }
    )
