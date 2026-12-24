from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.act_class_supply import ActClassSupply
from ihe.models.act_mood import ActMood
from ihe.models.cd import (
    Cd,
    Ce,
)
from ihe.models.coct_mt600000_uv06_destination import (
    CoctMt600000Uv06Destination,
)
from ihe.models.coct_mt600000_uv06_location import CoctMt600000Uv06Location
from ihe.models.coct_mt600000_uv06_origin import CoctMt600000Uv06Origin
from ihe.models.coct_mt600000_uv06_performer import CoctMt600000Uv06Performer
from ihe.models.coct_mt600000_uv06_pertinent_information import (
    CoctMt600000Uv06PertinentInformation,
)
from ihe.models.coct_mt600000_uv06_pertinent_information1 import (
    CoctMt600000Uv06PertinentInformation1,
)
from ihe.models.coct_mt600000_uv06_pertinent_information2 import (
    CoctMt600000Uv06PertinentInformation2,
)
from ihe.models.coct_mt600000_uv06_product import CoctMt600000Uv06Product
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt600000Uv06SupplyEvent:
    class Meta:
        name = "COCT_MT600000UV06.SupplyEvent"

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
    code: Cd | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    priority_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "priorityCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    product: list[CoctMt600000Uv06Product] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    performer: CoctMt600000Uv06Performer | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    origin: CoctMt600000Uv06Origin | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    destination: CoctMt600000Uv06Destination | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    location: CoctMt600000Uv06Location | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    pertinent_information1: list[
        CoctMt600000Uv06PertinentInformation1 | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "pertinentInformation1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    pertinent_information2: CoctMt600000Uv06PertinentInformation2 | None = (
        field(
            metadata={
                "name": "pertinentInformation2",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            }
        )
    )
    pertinent_information3: list[
        CoctMt600000Uv06PertinentInformation | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "pertinentInformation3",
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
    class_code: ActClassSupply = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    mood_code: ActMood = field(
        init=False,
        default=ActMood.EVN,
        metadata={
            "name": "moodCode",
            "type": "Attribute",
            "required": True,
        },
    )
