from ubl.models.common.ubl_common_aggregate_components_2_5 import AdditionalWebSite
from ubl.models.common.ubl_common_aggregate_components_2_5 import BusinessCapability
from ubl.models.common.ubl_common_aggregate_components_2_5 import BusinessParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PhysicalLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SocialMediaProfile
from ubl.models.common.ubl_common_basic_components_2_5 import BriefDescription
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CapabilityTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CountrySubentityCode
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointId
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import InformationUri
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import LogoReferenceId
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import PreviousVersionId
from ubl.models.common.ubl_common_basic_components_2_5 import SocialMediaTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import Telefax
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uri
from ubl.models.common.ubl_common_basic_components_2_5 import VersionId
from ubl.models.common.ubl_common_basic_components_2_5 import WebsiteUri
from ubl.models.maindoc.ubl_business_card_2_5 import BusinessCard
from xsdata.models.datatype import XmlDate


obj = BusinessCard(
    ublversion_id=UblversionId(
        value='2.2'
    ),
    id=Id(
        value='BC1-2016'
    ),
    issue_date=IssueDate(
        value=XmlDate(2016, 11, 7)
    ),
    version_id=VersionId(
        value='1.1'
    ),
    previous_version_id=PreviousVersionId(
        value='1.0'
    ),
    brief_description=(
        BriefDescription(
            value='OASIS is a nonprofit consortium that drives the development, convergence and adoption of open standards for the global information society.  OASIS promotes industry consensus and produces worldwide standards for security, Internet of Things, cloud computing, energy, content technologies, emergency management, and other areas. OASIS open standards offer the potential to lower cost, stimulate innovation, grow global markets, and protect the right of free choice of technology.  OASIS members broadly represent the marketplace of public and private sector technology leaders, users and influencers. The consortium has more than 5,000 participants representing over 600 organizations and individual members in more than 65 countries.  OASIS is distinguished by its transparent governance and operating procedures. Members themselves set the OASIS technical agenda, using a lightweight process expressly designed to promote industry consensus and unite disparate efforts. Completed work is ratified by open ballot. Governance is accountable and unrestricted. Officers of both the OASIS Board of Directors and Technical Advisory Board are chosen by democratic election to serve two-year terms. Consortium leadership is based on individual merit and is not tied to financial contribution, corporate standing, or special appointment.  OASIS Member Sections include AMQP, Emergency, IDtrust, LegalXML, Open CSA, OSLC, and WS-I.'
        ),
    ),
    sender_party=SenderParty(
        website_uri=WebsiteUri(
            value='https://www.oasis-open.org'
        ),
        logo_reference_id=LogoReferenceId(
            value='https://www.oasis-open.org/sites/www.oasis-open.org/files/logo.png'
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='OASIS'
                )
            ),
            PartyName(
                name=Name(
                    value='Organization for the Advancement of Structured Information Standards'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Corporate Drive Suite 150'
                ),
            ),
            building_number=BuildingNumber(
                value='35'
            ),
            city_name=(
                CityName(
                    value='Burlington'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='01803-4238'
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
        physical_location=PhysicalLocation(
            information_uri=InformationUri(
                value='https://goo.gl/maps/2k242'
            )
        ),
        contact=Contact(
            id=Id(
                value='1'
            ),
            telephone=Telephone(
                value='+1 781 425 5073'
            ),
            telefax=Telefax(
                value='+1 781 425 5072'
            ),
            electronic_mail=ElectronicMail(
                value='info@oasis-open.org'
            )
        ),
        additional_web_site=(
            AdditionalWebSite(
                id=Id(
                    value='1'
                ),
                name=Name(
                    value='RSS'
                ),
                uri=Uri(
                    value='https://www.oasis-open.org/feed'
                )
            ),
        ),
        social_media_profile=(
            SocialMediaProfile(
                id=Id(
                    value='1'
                ),
                name=Name(
                    value='LinkedIN'
                ),
                social_media_type_code=SocialMediaTypeCode(
                    value='Business'
                ),
                uri=Uri(
                    value='https://www.linkedin.com/company/oasis'
                )
            ),
            SocialMediaProfile(
                id=Id(
                    value='2'
                ),
                name=Name(
                    value='Twitter'
                ),
                uri=Uri(
                    value='http://twitter.com/OASISopen'
                )
            ),
            SocialMediaProfile(
                id=Id(
                    value='3'
                ),
                name=Name(
                    value='Facebook'
                ),
                uri=Uri(
                    value='http://facebook.com/oasis.open'
                )
            ),
            SocialMediaProfile(
                id=Id(
                    value='4'
                ),
                name=Name(
                    value='YouTube'
                ),
                uri=Uri(
                    value='http://www.youtube.com/oasisopen'
                )
            ),
            SocialMediaProfile(
                id=Id(
                    value='5'
                ),
                name=Name(
                    value='Google+'
                ),
                uri=Uri(
                    value='https://plus.google.com/+Oasis-openOrg'
                )
            ),
        )
    ),
    business_party=BusinessParty(
        endpoint_id=EndpointId(
            value='9994567987654',
            scheme_id='GLN',
            scheme_agency_id='9'
        ),
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='GB999999973',
                    scheme_id='GB:VAT'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='World Events Ltd.'
                )
            ),
        ),
        postal_address=PostalAddress(
            city_name=(
                CityName(
                    value='London'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='GB'
                )
            )
        )
    ),
    business_capability=(
        BusinessCapability(
            capability_type_code=CapabilityTypeCode(
                value='General'
            ),
            description=(
                Description(
                    value='Advancing open standards for the information society.'
                ),
            )
        ),
    )
)
