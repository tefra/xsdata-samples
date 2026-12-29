from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_gbmheader_type import (
    BaseGbmheaderType,
)
from generali.models.com.generali.enterprise_services.core.gbo.enterprise.organisation.v1.organisation_gbotype import (
    OrganisationGbotype,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbm/enterprise/organisation/v1"


@dataclass(kw_only=True)
class GetOrganisationGbmresponseType(BaseGbmheaderType):
    """
    The definition of the response message that supports retrieval of an
    Organisation.

    :ivar organisation_gbo: The business object to retrieve
    """

    class Meta:
        name = "GetOrganisationGBMResponseType"

    organisation_gbo: OrganisationGbotype = field(
        metadata={
            "name": "OrganisationGBO",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbm/enterprise/organisation/v1",
        }
    )
