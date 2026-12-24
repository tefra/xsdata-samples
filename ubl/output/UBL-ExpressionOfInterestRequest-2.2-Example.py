from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import ContractingParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import EconomicOperatorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyLegalEntity
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ProcurementProject
from ubl.models.common.ubl_common_aggregate_components_2_5 import ProcurementProjectLotReference
from ubl.models.common.ubl_common_basic_components_2_5 import AddressFormatCode
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import ContractFolderId
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointId
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import Note
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationName
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import Telefax
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.common.ubl_common_basic_components_2_5 import WebsiteUri
from ubl.models.maindoc.ubl_expression_of_interest_request_2_5 import ExpressionOfInterestRequest
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = ExpressionOfInterestRequest(
    ublversion_id=UblversionId(
        value='2.2'
    ),
    customization_id=CustomizationId(
        value='urn:www.cenbii.eu:transaction:BiiTrns081:ver2.0'
    ),
    profile_id=ProfileId(
        value='urn:www.cenbii.eu:profile:bii46:ver2.0'
    ),
    id=Id(
        value='234486-2017'
    ),
    uuid=Uuid(
        value='x2344vghjjrhhfhrrrgd4567'
    ),
    contract_folder_id=ContractFolderId(
        value='2017/S 214-3792289'
    ),
    issue_date=IssueDate(
        value=XmlDate(2017, 10, 16)
    ),
    issue_time=IssueTime(
        value=XmlTime(17, 30, 0, 0, 60)
    ),
    note=(
        Note(
            value='We are very interested please send us all information possible'
        ),
    ),
    economic_operator_party=EconomicOperatorParty(
        party=Party(
            website_uri=WebsiteUri(
                value='http://super.company.dk'
            ),
            endpoint_id=EndpointId(
                value='01842222222222',
                scheme_id='FI:OVT',
                scheme_agency_id='9'
            ),
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='5790000127777',
                        scheme_id='GLN',
                        scheme_agency_id='9'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='SuperCompany'
                    )
                ),
            ),
            postal_address=PostalAddress(
                address_format_code=AddressFormatCode(
                    value='Structured',
                    list_id='CENBII3',
                    list_agency_id='700'
                ),
                street_name=(
                    StreetName(
                        value='Korsbygade 34'
                    ),
                ),
                city_name=(
                    CityName(
                        value='Aalborg'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='9000'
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
                    registration_name=RegistrationName(
                        value='SuperCompany'
                    ),
                    company_id=CompanyId(
                        value='DK59873677',
                        scheme_id='DK:CVR'
                    )
                ),
            ),
            contact=Contact(
                id=Id(
                    value='7778'
                ),
                name=Name(
                    value='Ole Hansen'
                ),
                telephone=Telephone(
                    value='4526532147'
                ),
                telefax=Telefax(
                    value='4526532146'
                ),
                electronic_mail=ElectronicMail(
                    value='Ole@super.company.dk'
                )
            )
        )
    ),
    contracting_party=(
        ContractingParty(
            party=Party(
                endpoint_id=EndpointId(
                    value='01841111111111',
                    scheme_id='FI:OVT'
                ),
                party_identification=(
                    PartyIdentification(
                        id=Id(
                            value='5398000392577',
                            scheme_id='GLN',
                            scheme_agency_id='9'
                        )
                    ),
                ),
                party_name=(
                    PartyName(
                        name=Name(
                            value='FirstAgency'
                        )
                    ),
                ),
                contact=Contact(
                    name=Name(
                        value='Ole Ellerbæk Madsen'
                    )
                )
            )
        ),
    ),
    procurement_project=ProcurementProject(
        id=Id(
            value='DP'
        ),
        name=(
            Name(
                value='DigitalPost'
            ),
        ),
        description=(
            Description(
                value='Only Lot2'
            ),
        )
    ),
    procurement_project_lot_reference=(
        ProcurementProjectLotReference(
            id=Id(
                value='Lot2'
            )
        ),
    )
)
