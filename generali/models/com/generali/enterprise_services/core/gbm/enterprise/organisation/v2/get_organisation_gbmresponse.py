from __future__ import annotations

from dataclasses import dataclass

from generali.models.com.generali.enterprise_services.core.gbm.enterprise.organisation.v2.get_organisation_gbmresponse_type import (
    GetOrganisationGbmresponseType,
)

__NAMESPACE__ = "http://generali.com/enterprise-services/core/gbm/enterprise/organisation/v2"


@dataclass(kw_only=True)
class GetOrganisationGbmresponse(GetOrganisationGbmresponseType):
    """
    The definition of the response message that supports retrieval of an
    Organisation.
    """

    class Meta:
        name = "GetOrganisationGBMResponse"
        namespace = "http://generali.com/enterprise-services/core/gbm/enterprise/organisation/v2"
