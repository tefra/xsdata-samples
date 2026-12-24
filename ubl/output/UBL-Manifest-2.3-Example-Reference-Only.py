from ubl.models.common.ubl_common_aggregate_components_2_5 import AddressLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsigneeParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsignorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import DocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import IssuerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import SendingLogisticsOperatorParty
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingName
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CountrySubentity
from ubl.models.common.ubl_common_basic_components_2_5 import CountrySubentityCode
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentType
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Line
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import Postbox
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import Telefax
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.maindoc.ubl_manifest_2_5 import Manifest
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = Manifest(
    ublversion_id=UblversionId(
        value='2.3'
    ),
    customization_id=CustomizationId(
        value='urn:oasis:names:specification:ubl:xpath:ForwardingInstructions-2.0:samples-2.0-draft'
    ),
    profile_id=ProfileId(
        value='bpid:urn:oasis:names:draft:bpss:ubl-2-sample-international-scenario'
    ),
    id=Id(
        value='KHN23-44048'
    ),
    uuid=Uuid(
        value='6E09886B-DC6E-439F-82D1-7C83709652B1'
    ),
    issue_date=IssueDate(
        value=XmlDate(2005, 6, 24)
    ),
    issue_time=IssueTime(
        value=XmlTime(14, 20, 0, 0, 0)
    ),
    sending_logistics_operator_party=SendingLogisticsOperatorParty(
        party_name=(
            PartyName(
                name=Name(
                    value='One-Stop Forwarders'
                )
            ),
        ),
        postal_address=PostalAddress(
            postbox=Postbox(
                value='99043'
            ),
            city_name=(
                CityName(
                    value='Boston'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='02210'
                ),
            ),
            country_subentity_code=CountrySubentityCode(
                value='MA'
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='US'
                )
            )
        ),
        contact=Contact(
            name=Name(
                value='Con Solidador'
            ),
            telephone=Telephone(
                value=' +1 343 1453654'
            ),
            telefax=Telefax(
                value='+1 343 1453655'
            ),
            electronic_mail=ElectronicMail(
                value='ctanner@onestopfreight.com'
            )
        )
    ),
    consignor_party=ConsignorParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Consortial'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Boston Road'
                ),
            ),
            building_name=BuildingName(
                value='Suite M-102'
            ),
            building_number=BuildingNumber(
                value='630'
            ),
            city_name=(
                CityName(
                    value='Billerica'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='01821'
                ),
            ),
            country_subentity=(
                CountrySubentity(
                    value='Massachusetts'
                ),
            ),
            country_subentity_code=CountrySubentityCode(
                value='MA'
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='US'
                )
            )
        ),
        contact=Contact(
            name=Name(
                value='Mrs Bouquet'
            ),
            telephone=Telephone(
                value=' +1 158 1233714'
            ),
            telefax=Telefax(
                value='+ 1 158 1233856'
            ),
            electronic_mail=ElectronicMail(
                value='bouquet@fpconsortial.com'
            )
        )
    ),
    consignee_party=ConsigneeParty(
        party_name=(
            PartyName(
                name=Name(
                    value='IYT Corporation'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Avon Way'
                ),
            ),
            building_name=BuildingName(
                value='Thereabouts'
            ),
            building_number=BuildingNumber(
                value='56A'
            ),
            city_name=(
                CityName(
                    value='Bridgtow'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='ZZ99 1ZZ'
                ),
            ),
            country_subentity=(
                CountrySubentity(
                    value='Avon'
                ),
            ),
            address_line=(
                AddressLine(
                    line=(
                        Line(
                            value='3rd Floor, Room 5'
                        ),
                    )
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='GB'
                )
            )
        ),
        contact=Contact(
            name=Name(
                value='Mr Fred Churchill'
            ),
            telephone=Telephone(
                value='+44 127 2653214'
            ),
            telefax=Telefax(
                value='+44 127 2653215'
            ),
            electronic_mail=ElectronicMail(
                value='fred@iytcorporation.gov.uk'
            )
        )
    ),
    document_reference=(
        DocumentReference(
            id=Id(
                value='234534533'
            ),
            document_type=(
                DocumentType(
                    value='CMR'
                ),
            ),
            issuer_party=IssuerParty(
                party_name=(
                    PartyName(
                        name=Name(
                            value='Boston Road'
                        )
                    ),
                )
            )
        ),
        DocumentReference(
            id=Id(
                value='2343456533'
            ),
            document_type=(
                DocumentType(
                    value='CMR'
                ),
            ),
            issuer_party=IssuerParty(
                party_name=(
                    PartyName(
                        name=Name(
                            value='Boston Road'
                        )
                    ),
                )
            )
        ),
        DocumentReference(
            id=Id(
                value='XD534533'
            ),
            document_type=(
                DocumentType(
                    value='BOL'
                ),
            ),
            issuer_party=IssuerParty(
                party_name=(
                    PartyName(
                        name=Name(
                            value='Maersk'
                        )
                    ),
                )
            )
        ),
    )
)
