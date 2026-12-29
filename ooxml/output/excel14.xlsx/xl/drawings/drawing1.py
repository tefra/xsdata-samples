from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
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
from ooxml.models.st_blip_compression import StBlipCompression
from ooxml.models.st_edit_as_1 import StEditAs1
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.ws_dr import WsDr
from xsdata.formats.dataclass.models.generics import AnyElement


obj = WsDr(
    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor=[
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=2,
                col_off=0,
                row=3,
                row_off=0
            ),
            to=CtMarker3(
                col=5,
                col_off=121920,
                row=10,
                row_off=129540
            ),
            choice=CtPicture3(
                nv_pic_pr=CtPictureNonVisual3(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=2,
                        name='Picture 1'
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
                        embed='rId1',
                        cstate=StBlipCompression.PRINT
                    ),
                    tile_or_stretch=CtStretchInfoProperties(
                        fill_rect=CtRelativeRect(

                        )
                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=1219200,
                            y=571500
                        ),
                        ext=CtPositiveSize2D(
                            cx=1950720,
                            cy=1463040
                        )
                    ),
                    cust_geom_or_prst_geom=CtPresetGeometry2D(
                        av_lst=CtGeomGuideList(

                        ),
                        prst=StShapeType.DONUT
                    )
                )
            ),
            client_data=CtAnchorClientData(

            ),
            edit_as=StEditAs1.ONE_CELL
        ),
    ]
)
