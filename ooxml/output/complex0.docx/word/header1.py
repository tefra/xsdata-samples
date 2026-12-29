from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_color_2 import CtColor2
from ooxml.models.ct_drawing_3 import CtDrawing3
from ooxml.models.ct_effect_extent import CtEffectExtent
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_frame_pr import CtFramePr
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_locking import CtGraphicalObjectFrameLocking
from ooxml.models.ct_jc import CtJc
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_picture_properties import CtNonVisualPictureProperties
from ooxml.models.ct_p import CtP
from ooxml.models.ct_para_rpr import CtParaRpr
from ooxml.models.ct_picture_locking import CtPictureLocking
from ooxml.models.ct_picture_non_visual_1 import CtPictureNonVisual1
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_ppr import CtPpr
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic
from ooxml.models.hdr import Hdr
from ooxml.models.inline import Inline
from ooxml.models.pic import Pic
from ooxml.models.st_black_white_mode import StBlackWhiteMode
from ooxml.models.st_hanchor import StHanchor
from ooxml.models.st_jc_2 import StJc2
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_vanchor import StVanchor
from ooxml.models.st_wrap import StWrap
from ooxml.models.st_xalign import StXalign


obj = Hdr(
    choice=[
        CtP(
            p_pr=CtPpr(
                p_style=CtString2(
                    val='Header'
                ),
                frame_pr=CtFramePr(
                    wrap=StWrap.NONE,
                    h_anchor=StHanchor.PAGE,
                    v_anchor=StVanchor.PAGE,
                    x_align=StXalign.CENTER,
                    y=10081
                ),
                jc=CtJc(
                    val=StJc2.CENTER
                )
            ),
            choice=[
                CtR2(
                    r_pr=CtRpr2(
                        choice=[
                            CtFonts1(
                                ascii='Arial Narrow',
                                h_ansi='Arial Narrow',
                                cs='Arial Narrow'
                            ),
                            CtRpr2.B(

                            ),
                            CtRpr2.BCs(

                            ),
                            CtRpr2.Caps(

                            ),
                            CtRpr2.NoProof(

                            ),
                            CtColor2(
                                val=b'\xc0\xc0\xc0'
                            ),
                            CtRpr2.Sz(
                                val=20
                            ),
                            CtRpr2.SzCs(
                                val=20
                            ),
                            CtLanguage(
                                east_asia='zh-CN'
                            ),
                        ]
                    ),
                    choice=[
                        CtDrawing3(
                            anchor_or_inline=[
                                Inline(
                                    extent=CtPositiveSize2D(
                                        cx=6943725,
                                        cy=752475
                                    ),
                                    effect_extent=CtEffectExtent(
                                        l=19050,
                                        t=0,
                                        r=9525,
                                        b=0
                                    ),
                                    doc_pr=CtNonVisualDrawingProps(
                                        id=1,
                                        name='Picture 1'
                                    ),
                                    c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                                        graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                            no_change_aspect=True
                                        )
                                    ),
                                    graphic=Graphic(
                                        graphic_data=CtGraphicalObjectData(
                                            any_element=[
                                                Pic(
                                                    nv_pic_pr=CtPictureNonVisual1(
                                                        c_nv_pr=CtNonVisualDrawingProps(
                                                            id=0,
                                                            name='Picture 1'
                                                        ),
                                                        c_nv_pic_pr=CtNonVisualPictureProperties(
                                                            pic_locks=CtPictureLocking(
                                                                no_change_aspect=True,
                                                                no_change_arrowheads=True
                                                            )
                                                        )
                                                    ),
                                                    blip_fill=CtBlipFillProperties(
                                                        blip=CtBlip(
                                                            embed='rId1'
                                                        ),
                                                        src_rect=CtRelativeRect(

                                                        ),
                                                        tile_or_stretch=CtStretchInfoProperties(
                                                            fill_rect=CtRelativeRect(

                                                            )
                                                        )
                                                    ),
                                                    sp_pr=CtShapeProperties(
                                                        xfrm=CtTransform2D(
                                                            off=CtPoint2D(
                                                                x=0,
                                                                y=0
                                                            ),
                                                            ext=CtPositiveSize2D(
                                                                cx=6943725,
                                                                cy=752475
                                                            )
                                                        ),
                                                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                                                            av_lst=CtGeomGuideList(

                                                            ),
                                                            prst=StShapeType.RECT
                                                        ),
                                                        choice=CtNoFillProperties(

                                                        ),
                                                        ln=CtLineProperties(
                                                            choice=CtNoFillProperties(

                                                            ),
                                                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                                                lim=800000
                                                            ),
                                                            head_end=CtLineEndProperties(

                                                            ),
                                                            tail_end=CtLineEndProperties(

                                                            ),
                                                            w=9525
                                                        ),
                                                        bw_mode=StBlackWhiteMode.AUTO
                                                    )
                                                ),
                                            ],
                                            uri='http://schemas.openxmlformats.org/drawingml/2006/picture'
                                        )
                                    ),
                                    dist_t=0,
                                    dist_b=0,
                                    dist_l=0,
                                    dist_r=0
                                ),
                            ]
                        ),
                    ]
                ),
            ],
            rsid_r=b'\x00\xd5)\x91',
            rsid_rdefault=b"\x00\xc1'\xdd"
        ),
        CtP(
            p_pr=CtPpr(
                p_style=CtString2(
                    val='Header'
                ),
                jc=CtJc(
                    val=StJc2.CENTER
                )
            ),
            rsid_r=b'\x00\xd5)\x91',
            rsid_rdefault=b'\x00\xd5)\x91'
        ),
        CtP(
            p_pr=CtPpr(
                p_style=CtString2(
                    val='Header'
                ),
                jc=CtJc(
                    val=StJc2.CENTER
                ),
                r_pr=CtParaRpr(
                    choice=[
                        CtFonts1(
                            ascii='Arial Narrow',
                            h_ansi='Arial Narrow',
                            cs='Arial Narrow'
                        ),
                        CtParaRpr.B(

                        ),
                        CtParaRpr.BCs(

                        ),
                        CtParaRpr.Caps(

                        ),
                        CtColor2(
                            val=b'\xc0\xc0\xc0'
                        ),
                        CtParaRpr.Sz(
                            val=18
                        ),
                        CtParaRpr.SzCs(
                            val=18
                        ),
                    ]
                )
            ),
            rsid_r=b'\x00\xd5)\x91',
            rsid_rdefault=b'\x00\xd5)\x91'
        ),
    ]
)
