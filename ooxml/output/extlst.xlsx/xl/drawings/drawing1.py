from ooxml.models.chart import Chart
from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_graphical_object_frame_non_visual_1 import CtGraphicalObjectFrameNonVisual1
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.ct_two_cell_anchor import CtTwoCellAnchor
from ooxml.models.graphic import Graphic
from ooxml.models.ws_dr import WsDr


obj = WsDr(
    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor=[
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=4,
                col_off=0,
                row=1,
                row_off=0
            ),
            to=CtMarker3(
                col=11,
                col_off=304800,
                row=15,
                row_off=76200
            ),
            choice=CtGraphicalObjectFrame1(
                nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual1(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=2,
                        name='Chart 1'
                    ),
                    c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(

                    )
                ),
                xfrm=CtTransform2D(
                    off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    )
                ),
                graphic=Graphic(
                    graphic_data=CtGraphicalObjectData(
                        any_element=[
                            Chart(
                                id='rId1'
                            ),
                        ],
                        uri='http://schemas.openxmlformats.org/drawingml/2006/chart'
                    )
                ),
                macro=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
    ]
)
