from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.local_policies_type_local_policy_party_ids import (
    LocalPoliciesTypeLocalPolicyPartyIds,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.local_policies_type_local_policy_reinsurance_agreements import (
    LocalPoliciesTypeLocalPolicyReinsuranceAgreements,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.local_policies_type_local_policy_risks import (
    LocalPoliciesTypeLocalPolicyRisks,
)
from generali.models.com.generali.xmlns.services.program.feedback_program_service.v1.status import (
    Status,
)

__NAMESPACE__ = (
    "http://xmlns.generali.com/services/program/FeedbackProgramService/v1"
)


@dataclass(kw_only=True)
class LocalPoliciesTypeLocalPolicy:
    class Meta:
        global_type = False

    local_policy_id: str | None = field(
        default=None,
        metadata={
            "name": "LocalPolicyID",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "doc": (
                "Reference(s) used in the local system to represent this "
                "policy."
            ),
        },
    )
    local_policy_reference: str | None = field(
        default=None,
        metadata={
            "name": "LocalPolicyReference",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "doc": (
                "Reference(s) used in the local system to represent this "
                "policy, before a Policy ID is generated (introduced due to "
                "ESP requirement)"
            ),
        },
    )
    producing_office_ref: str | None = field(
        default=None,
        metadata={
            "name": "ProducingOfficeRef",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "doc": "This would be the Producing office Policy reference",
        },
    )
    reinsurance_policy_ref: str | None = field(
        default=None,
        metadata={
            "name": "ReinsurancePolicyRef",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "doc": (
                "This would be the Reinsurance Policy Reference used by "
                "Clearing house countries"
            ),
        },
    )
    status: Status = field(
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
        }
    )
    party_ids: LocalPoliciesTypeLocalPolicyPartyIds | None = field(
        default=None,
        metadata={
            "name": "PartyIDs",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
        },
    )
    risks: LocalPoliciesTypeLocalPolicyRisks | None = field(
        default=None,
        metadata={
            "name": "Risks",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
        },
    )
    reinsurance_agreements: (
        LocalPoliciesTypeLocalPolicyReinsuranceAgreements | None
    ) = field(
        default=None,
        metadata={
            "name": "ReinsuranceAgreements",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
        },
    )
    inception_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "InceptionDate",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "nillable": True,
        },
    )
    issuance_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "IssuanceDate",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "nillable": True,
        },
    )
    expiry_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpiryDate",
            "type": "Element",
            "namespace": "http://xmlns.generali.com/services/program/FeedbackProgramService/v1",
            "nillable": True,
        },
    )
