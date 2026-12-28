from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.act_relationship_has_component import (
    ActRelationshipHasComponent,
)
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_non_xmlbody import PocdMt000040NonXmlbody
from cda.models.pocd_mt000040_structured_body import PocdMt000040StructuredBody

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Component2:
    class Meta:
        name = "POCD_MT000040.Component2"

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
    non_xmlbody: PocdMt000040NonXmlbody | None = field(
        default=None,
        metadata={
            "name": "nonXMLBody",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    structured_body: PocdMt000040StructuredBody | None = field(
        default=None,
        metadata={
            "name": "structuredBody",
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
    type_code: ActRelationshipHasComponent = field(
        init=False,
        default=ActRelationshipHasComponent.COMP,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
    context_conduction_ind: str = field(
        init=False,
        default="true",
        metadata={
            "name": "contextConductionInd",
            "type": "Attribute",
            "pattern": r"^(?:true|false)$",
        },
    )
