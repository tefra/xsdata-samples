from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import ActivityOriginLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import ActivityPeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import AddressLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import BuyerCustomerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyTaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceiverParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SalesItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellerSupplierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import StandardItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import SupplyChainActivityDataLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxScheme
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingName
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import CopyIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import CountrySubentity
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import ExemptionReason
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Line
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import Note
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationName
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import SupplyChainActivityTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TaxTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Telefax
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.maindoc.ubl_product_activity_2_5 import ProductActivity
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = ProductActivity(
    ublversion_id=UblversionId(
        value='2.1'
    ),
    profile_id=ProfileId(
        value='bpid:urn:oasis:names:draft:bpss:ubl-2-1-cpfr-product-activity-draft'
    ),
    id=Id(
        value='PA_758494'
    ),
    copy_indicator=CopyIndicator(
        value=False
    ),
    uuid=Uuid(
        value='349ABBAE-DF9D-40B4-849F-94C5FF9D1AF4'
    ),
    issue_date=IssueDate(
        value=XmlDate(2005, 1, 10)
    ),
    issue_time=IssueTime(
        value=XmlTime(12, 0, 1, 0, 0)
    ),
    note=(
        Note(
            value='sample Document'
        ),
    ),
    activity_period=ActivityPeriod(
        start_date=StartDate(
            value=XmlDate(2005, 2, 26)
        ),
        end_date=EndDate(
            value=XmlDate(2005, 12, 26)
        )
    ),
    sender_party=SenderParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='6903148000007'
                )
            ),
        ),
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
                    value='Busy Street'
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
                    value='Farthing'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='AA99 1BB'
                ),
            ),
            country_subentity=(
                CountrySubentity(
                    value='Heremouthshire'
                ),
            ),
            address_line=(
                AddressLine(
                    line=(
                        Line(
                            value='The Roundabout'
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
        party_tax_scheme=(
            PartyTaxScheme(
                registration_name=RegistrationName(
                    value='Farthing Purchasing Consortium'
                ),
                company_id=CompanyId(
                    value='175 269 2355'
                ),
                exemption_reason=(
                    ExemptionReason(
                        value='N/A'
                    ),
                ),
                tax_scheme=TaxScheme(
                    id=Id(
                        value='VAT'
                    ),
                    tax_type_code=TaxTypeCode(
                        value='VAT'
                    )
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='Mrs Bouquet'
            ),
            telephone=Telephone(
                value='0158 1233714'
            ),
            telefax=Telefax(
                value='0158 1233856'
            ),
            electronic_mail=ElectronicMail(
                value='bouquet@fpconsortial.co.uk'
            )
        )
    ),
    receiver_party=ReceiverParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='2203148000007'
                )
            ),
        ),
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
        party_tax_scheme=(
            PartyTaxScheme(
                registration_name=RegistrationName(
                    value='Bridgtow District Council'
                ),
                company_id=CompanyId(
                    value='12356478'
                ),
                exemption_reason=(
                    ExemptionReason(
                        value='Local Authority'
                    ),
                ),
                tax_scheme=TaxScheme(
                    id=Id(
                        value='UK VAT'
                    ),
                    tax_type_code=TaxTypeCode(
                        value='VAT'
                    )
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='Mr Fred Churchill'
            ),
            telephone=Telephone(
                value='0127 2653214'
            ),
            telefax=Telefax(
                value='0127 2653215'
            ),
            electronic_mail=ElectronicMail(
                value='fred@iytcorporation.gov.uk'
            )
        )
    ),
    supply_chain_activity_data_line=(
        SupplyChainActivityDataLine(
            id=Id(
                value='SCADL_SHIPMENT001'
            ),
            supply_chain_activity_type_code=SupplyChainActivityTypeCode(
                value='SHIPMENTS'
            ),
            buyer_customer_party=BuyerCustomerParty(
                party=Party(
                    party_identification=(
                        PartyIdentification(
                            id=Id(
                                value='2203148000007'
                            )
                        ),
                    )
                )
            ),
            seller_supplier_party=SellerSupplierParty(
                party=Party(
                    party_identification=(
                        PartyIdentification(
                            id=Id(
                                value='6903148000007'
                            )
                        ),
                    )
                )
            ),
            activity_origin_location=ActivityOriginLocation(
                id=Id(
                    value='1234567890'
                )
            ),
            sales_item=(
                SalesItem(
                    quantity=Quantity(
                        value=Decimal(20),
                        unit_code='KGM'
                    ),
                    item=Item(
                        standard_item_identification=StandardItemIdentification(
                            id=Id(
                                value='06110123456784'
                            )
                        )
                    )
                ),
            )
        ),
    )
)
