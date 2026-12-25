from decimal import Decimal
from netex.models.exterior import Exterior
from netex.models.general_zone import GeneralZone
from netex.models.linear_ring import LinearRing
from netex.models.location_structure_2 import LocationStructure2
from netex.models.polygon import Polygon
from netex.models.pos import Pos
from netex.models.simple_point_version_structure import SimplePointVersionStructure


obj = GeneralZone(
    id='1',
    centroid=SimplePointVersionStructure(
        location=LocationStructure2(
            pos=Pos(
                value=[
                    12345.67,
                ]
            ),
            precision=Decimal(12)
        )
    ),
    polygon_or_multi_surface=Polygon(
        id='a1234',
        srs_name='wgs84',
        exterior=Exterior(
            linear_ring=LinearRing(
                pos_or_point_property_or_pos_list=[
                    Pos(
                        value=[
                            12345.78,
                            2345.2,
                        ]
                    ),
                    Pos(
                        value=[
                            12345.76,
                            2346.2,
                        ]
                    ),
                    Pos(
                        value=[
                            12345.88,
                            2345.3,
                        ]
                    ),
                    Pos(
                        value=[
                            12346.18,
                            2344.2,
                        ]
                    ),
                ]
            )
        )
    )
)
