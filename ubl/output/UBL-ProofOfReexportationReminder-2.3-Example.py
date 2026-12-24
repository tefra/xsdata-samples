from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExportingGuarantorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItemPassportCounterfoil
from ubl.models.common.ubl_common_aggregate_components_2_5 import ImportingCustomsParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ImportingGuarantorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyLegalEntity
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ProofOfReexportationRequestDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import VoucherDocumentReference
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import GoodsItemPassportId
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import ProcedureCode
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.maindoc.ubl_proof_of_reexportation_reminder_2_5 import ProofOfReexportationReminder
from xsdata.models.datatype import XmlDate


obj = ProofOfReexportationReminder(
    id=Id(
        value='A2344'
    ),
    issue_date=IssueDate(
        value=XmlDate(2019, 6, 21)
    ),
    procedure_code=ProcedureCode(
        value='A-letter'
    ),
    proof_of_reexportation_request_document_reference=ProofOfReexportationRequestDocumentReference(
        id=Id(
            value='A2344'
        )
    ),
    importing_guarantor_party=ImportingGuarantorParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Deutscher Industrie- und Handelskammertag e.V.'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Breite Straße'
                ),
            ),
            building_number=BuildingNumber(
                value='29'
            ),
            city_name=(
                CityName(
                    value='Berlin'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='10178'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DE'
                )
            )
        ),
        party_legal_entity=(
            PartyLegalEntity(
                company_id=CompanyId(
                    value='DE122125278'
                )
            ),
        )
    ),
    exporting_guarantor_party=ExportingGuarantorParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Dansk Erhverv'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Slotsholmsgade'
                ),
            ),
            building_number=BuildingNumber(
                value='1'
            ),
            city_name=(
                CityName(
                    value='København K'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='1216'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DK'
                )
            )
        ),
        party_legal_entity=(
            PartyLegalEntity(
                company_id=CompanyId(
                    value='DK43232010'
                )
            ),
        )
    ),
    importing_customs_party=ImportingCustomsParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Zollamt'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Tollbrettkoppel'
                ),
            ),
            building_number=BuildingNumber(
                value='8'
            ),
            city_name=(
                CityName(
                    value='Heiligenhafen'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='23774'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DE'
                )
            )
        )
    ),
    goods_item_passport_counterfoil=(
        GoodsItemPassportCounterfoil(
            id=Id(
                value='645634567'
            ),
            goods_item_passport_id=GoodsItemPassportId(
                value='ata01661'
            ),
            voucher_document_reference=(
                VoucherDocumentReference(
                    id=Id(
                        value='23445567'
                    )
                ),
            )
        ),
    )
)
