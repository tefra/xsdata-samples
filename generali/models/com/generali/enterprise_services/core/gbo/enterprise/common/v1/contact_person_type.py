from __future__ import annotations

from dataclasses import dataclass, field

from generali.models.com.generali.enterprise_services.core.gbo.common.v1.base_identified_component_type import (
    BaseIdentifiedComponentType,
)
from generali.models.com.generali.enterprise_services.core.gbo.enterprise.common.v1.contact_person_type_contact_points import (
    ContactPersonTypeContactPoints,
)
from generali.models.com.generali.enterprise_services.core.gbo.enterprise.common.v1.individual_actor_type import (
    IndividualActorType,
)

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1"
)


@dataclass(kw_only=True)
class ContactPersonType(BaseIdentifiedComponentType):
    """
    :ivar individual: The details of the individual who is the contact.
    :ivar contact_points: The set of contact points for the contact
        person.
    """

    individual: IndividualActorType = field(
        metadata={
            "name": "Individual",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        }
    )
    contact_points: ContactPersonTypeContactPoints | None = field(
        default=None,
        metadata={
            "name": "ContactPoints",
            "type": "Element",
            "namespace": "http://generali.com/enterprise-services/core/gbo/enterprise/common/v1",
        },
    )
