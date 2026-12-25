from decimal import Decimal
from netex.models.line_string import LineString
from netex.models.link_projection import LinkProjection
from netex.models.link_ref_structure import LinkRefStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.off_site_path_link import OffSitePathLink
from netex.models.place_ref_structure import PlaceRefStructure
from netex.models.point_on_link_ref_structure import PointOnLinkRefStructure
from netex.models.pos_list import PosList
from netex.models.projections_rel_structure import ProjectionsRelStructure
from netex.models.site_path_link_end_structure import SitePathLinkEndStructure


obj = OffSitePathLink(
    id='1',
    name=MultilingualString(
        content=[
            'pGNVZIcJ4ldFD',
        ]
    ),
    distance=Decimal('2017586184.321'),
    line_string=LineString(
        id='ID000',
        pos_or_point_property_or_pos_list=[
            PosList(
                value=[
                    2028559675.353,
                    -2022783697.174,
                    1915199261.096,
                    -736940877.207,
                    1690118703.459,
                    204096403.425,
                    -916241128.568,
                ]
            ),
        ]
    ),
    projections=ProjectionsRelStructure(
        projection_ref_or_projection=[
            LinkProjection(
                id='1',
                projected_link_ref=LinkRefStructure(
                    value='',
                    ref='CWOpU2rTG72xeFlNrvQHG9shrcV'
                ),
                project_to_link_ref=LinkRefStructure(
                    value='',
                    ref='FZ5BC2'
                ),
                start_point_on_link_ref_or_start_point_on_link_by_value=PointOnLinkRefStructure(
                    value='',
                    ref='dJ04mipbG5LdwOp.YVojmtyLOr'
                ),
                end_point_on_link_ref_or_end_point_on_link_by_value=PointOnLinkRefStructure(
                    value='',
                    ref='dw410wDHuMazGN_NnSViALHYGWOE'
                )
            ),
        ]
    ),
    from_value=SitePathLinkEndStructure(
        choice=PlaceRefStructure(
            value='',
            ref='BjIFF33abkA'
        )
    ),
    to=SitePathLinkEndStructure(
        choice=PlaceRefStructure(
            value='',
            ref='YsULOUOLtBVPXx07aqfW'
        )
    )
)
