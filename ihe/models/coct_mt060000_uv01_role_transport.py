from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt060000_uv01_entity import CoctMt060000Uv01Entity
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_mutual_relationship import (
    RoleClassMutualRelationship,
)
from ihe.models.role_class_ontological import RoleClassOntological
from ihe.models.role_class_partitive import RoleClassPartitive
from ihe.models.role_class_passive import RoleClassPassive
from ihe.models.role_class_root_value import RoleClassRootValue

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt060000Uv01RoleTransport:
    class Meta:
        name = "COCT_MT060000UV01.RoleTransport"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: Ii | None = field(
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
    playing_entity: CoctMt060000Uv01Entity | None = field(
        default=None,
        metadata={
            "name": "playingEntity",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: (
        RoleClassMutualRelationship
        | RoleClassPassive
        | str
        | RoleClassOntological
        | RoleClassPartitive
        | RoleClassRootValue
    ) = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        }
    )
