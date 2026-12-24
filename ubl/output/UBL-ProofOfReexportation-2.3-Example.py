from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsOfficeLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import DocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExportingGuarantorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItemPassportCounterfoil
from ubl.models.common.ubl_common_aggregate_components_2_5 import ImportingGuarantorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyLegalEntity
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReexportationEvidence
from ubl.models.common.ubl_common_aggregate_components_2_5 import VoucherDocumentReference
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentType
from ubl.models.common.ubl_common_basic_components_2_5 import EvidenceTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import GoodsItemPassportId
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.maindoc.ubl_proof_of_reexportation_2_5 import ProofOfReexportation
from xsdata.models.datatype import XmlDate


obj = ProofOfReexportation(
    id=Id(
        value='23424244'
    ),
    issue_date=IssueDate(
        value=XmlDate(2019, 5, 8)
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
    goods_item_passport_counterfoil=(
        GoodsItemPassportCounterfoil(
            id=Id(
                value='645634567'
            ),
            goods_item_passport_id=GoodsItemPassportId(
                value='ata01661'
            ),
            customs_office_location=CustomsOfficeLocation(
                name=Name(
                    value='Heiligenhafen'
                )
            ),
            voucher_document_reference=(
                VoucherDocumentReference(
                    id=Id(
                        value='5234533222'
                    )
                ),
            )
        ),
        GoodsItemPassportCounterfoil(
            id=Id(
                value='634563324'
            ),
            goods_item_passport_id=GoodsItemPassportId(
                value='ata01661'
            ),
            customs_office_location=CustomsOfficeLocation(
                name=Name(
                    value='Bietingen'
                )
            ),
            voucher_document_reference=(
                VoucherDocumentReference(
                    id=Id(
                        value='52345423423'
                    )
                ),
            )
        ),
    ),
    reexportation_evidence=(
        ReexportationEvidence(
            evidence_type_code=EvidenceTypeCode(
                value='mail'
            ),
            description=(
                Description(
                    value='Received mail from Frau Gerlung'
                ),
            ),
            document_reference=(
                DocumentReference(
                    id=Id(
                        value='34563456'
                    ),
                    document_type=(
                        DocumentType(
                            value='ATA carnet, paper'
                        ),
                    )
                ),
            )
        ),
    )
)
