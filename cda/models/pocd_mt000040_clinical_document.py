from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.act_clinical_document import ActClinicalDocument
from cda.models.act_mood import ActMood
from cda.models.category import Category
from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.int_mod import Int
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_authenticator import PocdMt000040Authenticator
from cda.models.pocd_mt000040_author import PocdMt000040Author
from cda.models.pocd_mt000040_authorization import PocdMt000040Authorization
from cda.models.pocd_mt000040_component1 import PocdMt000040Component1
from cda.models.pocd_mt000040_component2 import PocdMt000040Component2
from cda.models.pocd_mt000040_custodian import PocdMt000040Custodian
from cda.models.pocd_mt000040_data_enterer import PocdMt000040DataEnterer
from cda.models.pocd_mt000040_documentation_of import (
    PocdMt000040DocumentationOf,
)
from cda.models.pocd_mt000040_in_fulfillment_of import (
    PocdMt000040InFulfillmentOf,
)
from cda.models.pocd_mt000040_informant12 import PocdMt000040Informant12
from cda.models.pocd_mt000040_information_recipient import (
    PocdMt000040InformationRecipient,
)
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_legal_authenticator import (
    PocdMt000040LegalAuthenticator,
)
from cda.models.pocd_mt000040_participant1 import PocdMt000040Participant1
from cda.models.pocd_mt000040_record_target import PocdMt000040RecordTarget
from cda.models.pocd_mt000040_related_document import (
    PocdMt000040RelatedDocument,
)
from cda.models.st import St
from cda.models.status_code import StatusCode
from cda.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040ClinicalDocument:
    class Meta:
        name = "POCD_MT000040.ClinicalDocument"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId = field(
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    id: Ii = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    category: list[Category] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    code: Ce = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    title: St | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    status_code: StatusCode | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    effective_time: Ts = field(
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    confidentiality_code: Ce = field(
        metadata={
            "name": "confidentialityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    language_code: Cs | None = field(
        default=None,
        metadata={
            "name": "languageCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    set_id: Ii | None = field(
        default=None,
        metadata={
            "name": "setId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    version_number: Int | None = field(
        default=None,
        metadata={
            "name": "versionNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    copy_time: Ts | None = field(
        default=None,
        metadata={
            "name": "copyTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    record_target: list[PocdMt000040RecordTarget] = field(
        default_factory=list,
        metadata={
            "name": "recordTarget",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    author: list[PocdMt000040Author] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    data_enterer: PocdMt000040DataEnterer | None = field(
        default=None,
        metadata={
            "name": "dataEnterer",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    informant: list[PocdMt000040Informant12] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    custodian: PocdMt000040Custodian = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    information_recipient: list[PocdMt000040InformationRecipient] = field(
        default_factory=list,
        metadata={
            "name": "informationRecipient",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    legal_authenticator: PocdMt000040LegalAuthenticator | None = field(
        default=None,
        metadata={
            "name": "legalAuthenticator",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    authenticator: list[PocdMt000040Authenticator] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    participant: list[PocdMt000040Participant1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    in_fulfillment_of: list[PocdMt000040InFulfillmentOf] = field(
        default_factory=list,
        metadata={
            "name": "inFulfillmentOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    documentation_of: list[PocdMt000040DocumentationOf] = field(
        default_factory=list,
        metadata={
            "name": "documentationOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    related_document: list[PocdMt000040RelatedDocument] = field(
        default_factory=list,
        metadata={
            "name": "relatedDocument",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    authorization: list[PocdMt000040Authorization] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    component_of: PocdMt000040Component1 | None = field(
        default=None,
        metadata={
            "name": "componentOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    component: PocdMt000040Component2 = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: ActClinicalDocument = field(
        init=False,
        default=ActClinicalDocument.DOCCLIN,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
    mood_code: ActMood = field(
        init=False,
        default=ActMood.EVN,
        metadata={
            "name": "moodCode",
            "type": "Attribute",
        },
    )
