from decimal import Decimal
from netex.models.link_ref_structure import LinkRefStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.point_2 import Point2
from netex.models.point_projection import PointProjection
from netex.models.point_ref_structure import PointRefStructure
from netex.models.pos import Pos
from netex.models.projections_rel_structure import ProjectionsRelStructure


obj = Point2(
    id='1',
    name=MultilingualString(
        content=[
            'example',
        ]
    ),
    location=LocationStructure2(
        pos=Pos(
            value=[
                -606731799.854,
                -1297377369.241,
            ]
        ),
        precision=Decimal('434009368.11')
    ),
    point_number='p-87oITOs',
    projections=ProjectionsRelStructure(
        projection_ref_or_projection=[
            PointProjection(
                id='1',
                projected_point_ref=PointRefStructure(
                    value='',
                    ref='PzB9e4n08lkJ'
                ),
                project_to_point_ref=PointRefStructure(
                    value='',
                    ref='af2DStnLh_T5Q'
                ),
                project_to_link_ref=LinkRefStructure(
                    value='',
                    ref='GHBFtgtWSxR'
                ),
                distance=Decimal('-1681111194.552')
            ),
        ]
    )
)
