from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cd import Ce
from cda.models.cs import Cs
from cda.models.deceased_ind import DeceasedInd
from cda.models.deceased_time import DeceasedTime
from cda.models.desc import Desc
from cda.models.entity_class import EntityClass
from cda.models.entity_determiner import EntityDeterminer
from cda.models.ethnic_group_code import EthnicGroupCode
from cda.models.ii import Ii
from cda.models.multiple_birth_ind import MultipleBirthInd
from cda.models.multiple_birth_order_number import MultipleBirthOrderNumber
from cda.models.null_flavor import NullFlavor
from cda.models.pn import Pn
from cda.models.pocd_mt000040_birthplace import PocdMt000040Birthplace
from cda.models.pocd_mt000040_guardian import PocdMt000040Guardian
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_language_communication import (
    PocdMt000040LanguageCommunication,
)
from cda.models.race_code import RaceCode
from cda.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040Patient:
    class Meta:
        name = "POCD_MT000040.Patient"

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
    id: Ii | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    name: list[Pn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    desc: Desc | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    administrative_gender_code: Ce | None = field(
        default=None,
        metadata={
            "name": "administrativeGenderCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    birth_time: Ts | None = field(
        default=None,
        metadata={
            "name": "birthTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    deceased_ind: DeceasedInd | None = field(
        default=None,
        metadata={
            "name": "deceasedInd",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    deceased_time: DeceasedTime | None = field(
        default=None,
        metadata={
            "name": "deceasedTime",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    multiple_birth_ind: MultipleBirthInd | None = field(
        default=None,
        metadata={
            "name": "multipleBirthInd",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    multiple_birth_order_number: MultipleBirthOrderNumber | None = field(
        default=None,
        metadata={
            "name": "multipleBirthOrderNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    marital_status_code: Ce | None = field(
        default=None,
        metadata={
            "name": "maritalStatusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    religious_affiliation_code: Ce | None = field(
        default=None,
        metadata={
            "name": "religiousAffiliationCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    race_code: Ce | None = field(
        default=None,
        metadata={
            "name": "raceCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    hl7_org_sdtc_race_code: list[RaceCode] = field(
        default_factory=list,
        metadata={
            "name": "raceCode",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    ethnic_group_code: Ce | None = field(
        default=None,
        metadata={
            "name": "ethnicGroupCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    hl7_org_sdtc_ethnic_group_code: list[EthnicGroupCode] = field(
        default_factory=list,
        metadata={
            "name": "ethnicGroupCode",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    guardian: list[PocdMt000040Guardian] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    birthplace: PocdMt000040Birthplace | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    language_communication: list[PocdMt000040LanguageCommunication] = field(
        default_factory=list,
        metadata={
            "name": "languageCommunication",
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
    class_code: EntityClass = field(
        init=False,
        default=EntityClass.PSN,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
    determiner_code: EntityDeterminer = field(
        init=False,
        default=EntityDeterminer.INSTANCE,
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        },
    )
