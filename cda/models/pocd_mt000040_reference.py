from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.bl import Bl
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_external_act import PocdMt000040ExternalAct
from cda.models.pocd_mt000040_external_document import (
    PocdMt000040ExternalDocument,
)
from cda.models.pocd_mt000040_external_observation import (
    PocdMt000040ExternalObservation,
)
from cda.models.pocd_mt000040_external_procedure import (
    PocdMt000040ExternalProcedure,
)
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.x_act_relationship_external_reference import (
    XActRelationshipExternalReference,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Reference:
    class Meta:
        name = "POCD_MT000040.Reference"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    seperatable_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "seperatableInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    external_act: PocdMt000040ExternalAct | None = field(
        default=None,
        metadata={
            "name": "externalAct",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    external_observation: PocdMt000040ExternalObservation | None = field(
        default=None,
        metadata={
            "name": "externalObservation",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    external_procedure: PocdMt000040ExternalProcedure | None = field(
        default=None,
        metadata={
            "name": "externalProcedure",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    external_document: PocdMt000040ExternalDocument | None = field(
        default=None,
        metadata={
            "name": "externalDocument",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: XActRelationshipExternalReference = field(
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        }
    )
