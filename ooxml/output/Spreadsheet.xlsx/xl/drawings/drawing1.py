from ooxml.models.chart import Chart
from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_graphical_object_frame_non_visual_1 import CtGraphicalObjectFrameNonVisual1
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_picture_properties import CtNonVisualPictureProperties
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_picture_3 import CtPicture3
from ooxml.models.ct_picture_locking import CtPictureLocking
from ooxml.models.ct_picture_non_visual_3 import CtPictureNonVisual3
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.ct_two_cell_anchor import CtTwoCellAnchor
from ooxml.models.graphic import Graphic
from ooxml.models.st_edit_as_1 import StEditAs1
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.ws_dr import WsDr
from xsdata.formats.dataclass.models.generics import AnyElement


obj = WsDr(
    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor=[
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=5,
                col_off=552450,
                row=9,
                row_off=33337
            ),
            to=CtMarker3(
                col=13,
                col_off=247650,
                row=23,
                row_off=109537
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
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=15,
                col_off=38100,
                row=2,
                row_off=171450
            ),
            to=CtMarker3(
                col=19,
                col_off=447675,
                row=13,
                row_off=37345
            ),
            choice=CtPicture3(
                nv_pic_pr=CtPictureNonVisual3(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=3,
                        name='Picture 2'
                    ),
                    c_nv_pic_pr=CtNonVisualPictureProperties(
                        pic_locks=CtPictureLocking(
                            no_change_aspect=True
                        )
                    )
                ),
                blip_fill=CtBlipFillProperties(
                    blip=CtBlip(
                        ext_lst=CtOfficeArtExtensionList(
                            ext=[
                                CtOfficeArtExtension(
                                    any_element=[
                                        AnyElement(
                                            qname='{http://schemas.microsoft.com/office/drawing/2010/main}useLocalDpi',
                                            text='',
                                            attributes={
                                                'val': '0',
                                            }
                                        ),
                                    ],
                                    uri='{28A0092B-C50C-407E-A947-70E740481C1C}'
                                ),
                            ]
                        ),
                        embed='rId2'
                    ),
                    tile_or_stretch=CtStretchInfoProperties(
                        fill_rect=CtRelativeRect(

                        )
                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=9182100,
                            y=552450
                        ),
                        ext=CtPositiveSize2D(
                            cx=2847975,
                            cy=2132845
                        )
                    ),
                    cust_geom_or_prst_geom=CtPresetGeometry2D(
                        av_lst=CtGeomGuideList(

                        ),
                        prst=StShapeType.RECT
                    )
                )
            ),
            client_data=CtAnchorClientData(

            ),
            edit_as=StEditAs1.ONE_CELL
        ),
    ]
)
