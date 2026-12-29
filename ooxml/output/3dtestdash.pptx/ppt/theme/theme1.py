from ooxml.models.ct_background_fill_style_list import CtBackgroundFillStyleList
from ooxml.models.ct_base_styles import CtBaseStyles
from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_color_scheme import CtColorScheme
from ooxml.models.ct_color_scheme_list import CtColorSchemeList
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_effect_style_item import CtEffectStyleItem
from ooxml.models.ct_effect_style_list import CtEffectStyleList
from ooxml.models.ct_fill_style_list import CtFillStyleList
from ooxml.models.ct_font_collection import CtFontCollection
from ooxml.models.ct_font_scheme_1 import CtFontScheme1
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_gradient_stop_1 import CtGradientStop1
from ooxml.models.ct_gradient_stop_list import CtGradientStopList
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_line_style_list import CtLineStyleList
from ooxml.models.ct_linear_shade_properties import CtLinearShadeProperties
from ooxml.models.ct_object_style_defaults import CtObjectStyleDefaults
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
from ooxml.models.ct_preset_line_dash_properties import CtPresetLineDashProperties
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_style_matrix import CtStyleMatrix
from ooxml.models.ct_supplemental_font import CtSupplementalFont
from ooxml.models.ct_system_color import CtSystemColor
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.st_compound_line import StCompoundLine
from ooxml.models.st_line_cap import StLineCap
from ooxml.models.st_pen_alignment import StPenAlignment
from ooxml.models.st_preset_line_dash_val import StPresetLineDashVal
from ooxml.models.st_rect_alignment import StRectAlignment
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_system_color_val import StSystemColorVal
from ooxml.models.theme import Theme
from xsdata.formats.dataclass.models.generics import AnyElement


obj = Theme(
    theme_elements=CtBaseStyles(
        clr_scheme=CtColorScheme(
            dk1=CtColor1(
                choice=CtSystemColor(
                    val=StSystemColorVal.WINDOW_TEXT,
                    last_clr=b'\x00\x00\x00'
                )
            ),
            lt1=CtColor1(
                choice=CtSystemColor(
                    val=StSystemColorVal.WINDOW,
                    last_clr=b'\xff\xff\xff'
                )
            ),
            dk2=CtColor1(
                choice=CtSrgbColor(
                    val=b'DTj'
                )
            ),
            lt2=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xe7\xe6\xe6'
                )
            ),
            accent1=CtColor1(
                choice=CtSrgbColor(
                    val=b'Dr\xc4'
                )
            ),
            accent2=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xed}1'
                )
            ),
            accent3=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xa5\xa5\xa5'
                )
            ),
            accent4=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xff\xc0\x00'
                )
            ),
            accent5=CtColor1(
                choice=CtSrgbColor(
                    val=b'[\x9b\xd5'
                )
            ),
            accent6=CtColor1(
                choice=CtSrgbColor(
                    val=b'p\xadG'
                )
            ),
            hlink=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x05c\xc1'
                )
            ),
            fol_hlink=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x95Or'
                )
            ),
            name='Office'
        ),
        font_scheme=CtFontScheme1(
            major_font=CtFontCollection(
                latin=CtTextFont(
                    typeface='Calibri Light',
                    panose=b'\x02\x0f\x03\x02\x02\x02\x04\x03\x02\x04'
                ),
                ea=CtTextFont(
                    typeface=''
                ),
                cs=CtTextFont(
                    typeface=''
                ),
                font=[
                    CtSupplementalFont(
                        script='Jpan',
                        typeface='游ゴシック Light'
                    ),
                    CtSupplementalFont(
                        script='Hang',
                        typeface='맑은 고딕'
                    ),
                    CtSupplementalFont(
                        script='Hans',
                        typeface='等线 Light'
                    ),
                    CtSupplementalFont(
                        script='Hant',
                        typeface='新細明體'
                    ),
                    CtSupplementalFont(
                        script='Arab',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Hebr',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Thai',
                        typeface='Angsana New'
                    ),
                    CtSupplementalFont(
                        script='Ethi',
                        typeface='Nyala'
                    ),
                    CtSupplementalFont(
                        script='Beng',
                        typeface='Vrinda'
                    ),
                    CtSupplementalFont(
                        script='Gujr',
                        typeface='Shruti'
                    ),
                    CtSupplementalFont(
                        script='Khmr',
                        typeface='MoolBoran'
                    ),
                    CtSupplementalFont(
                        script='Knda',
                        typeface='Tunga'
                    ),
                    CtSupplementalFont(
                        script='Guru',
                        typeface='Raavi'
                    ),
                    CtSupplementalFont(
                        script='Cans',
                        typeface='Euphemia'
                    ),
                    CtSupplementalFont(
                        script='Cher',
                        typeface='Plantagenet Cherokee'
                    ),
                    CtSupplementalFont(
                        script='Yiii',
                        typeface='Microsoft Yi Baiti'
                    ),
                    CtSupplementalFont(
                        script='Tibt',
                        typeface='Microsoft Himalaya'
                    ),
                    CtSupplementalFont(
                        script='Thaa',
                        typeface='MV Boli'
                    ),
                    CtSupplementalFont(
                        script='Deva',
                        typeface='Mangal'
                    ),
                    CtSupplementalFont(
                        script='Telu',
                        typeface='Gautami'
                    ),
                    CtSupplementalFont(
                        script='Taml',
                        typeface='Latha'
                    ),
                    CtSupplementalFont(
                        script='Syrc',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Orya',
                        typeface='Kalinga'
                    ),
                    CtSupplementalFont(
                        script='Mlym',
                        typeface='Kartika'
                    ),
                    CtSupplementalFont(
                        script='Laoo',
                        typeface='DokChampa'
                    ),
                    CtSupplementalFont(
                        script='Sinh',
                        typeface='Iskoola Pota'
                    ),
                    CtSupplementalFont(
                        script='Mong',
                        typeface='Mongolian Baiti'
                    ),
                    CtSupplementalFont(
                        script='Viet',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Uigh',
                        typeface='Microsoft Uighur'
                    ),
                    CtSupplementalFont(
                        script='Geor',
                        typeface='Sylfaen'
                    ),
                    CtSupplementalFont(
                        script='Armn',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Bugi',
                        typeface='Leelawadee UI'
                    ),
                    CtSupplementalFont(
                        script='Bopo',
                        typeface='Microsoft JhengHei'
                    ),
                    CtSupplementalFont(
                        script='Java',
                        typeface='Javanese Text'
                    ),
                    CtSupplementalFont(
                        script='Lisu',
                        typeface='Segoe UI'
                    ),
                    CtSupplementalFont(
                        script='Mymr',
                        typeface='Myanmar Text'
                    ),
                    CtSupplementalFont(
                        script='Nkoo',
                        typeface='Ebrima'
                    ),
                    CtSupplementalFont(
                        script='Olck',
                        typeface='Nirmala UI'
                    ),
                    CtSupplementalFont(
                        script='Osma',
                        typeface='Ebrima'
                    ),
                    CtSupplementalFont(
                        script='Phag',
                        typeface='Phagspa'
                    ),
                    CtSupplementalFont(
                        script='Syrn',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Syrj',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Syre',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Sora',
                        typeface='Nirmala UI'
                    ),
                    CtSupplementalFont(
                        script='Tale',
                        typeface='Microsoft Tai Le'
                    ),
                    CtSupplementalFont(
                        script='Talu',
                        typeface='Microsoft New Tai Lue'
                    ),
                    CtSupplementalFont(
                        script='Tfng',
                        typeface='Ebrima'
                    ),
                ]
            ),
            minor_font=CtFontCollection(
                latin=CtTextFont(
                    typeface='Calibri',
                    panose=b'\x02\x0f\x05\x02\x02\x02\x04\x03\x02\x04'
                ),
                ea=CtTextFont(
                    typeface=''
                ),
                cs=CtTextFont(
                    typeface=''
                ),
                font=[
                    CtSupplementalFont(
                        script='Jpan',
                        typeface='游ゴシック'
                    ),
                    CtSupplementalFont(
                        script='Hang',
                        typeface='맑은 고딕'
                    ),
                    CtSupplementalFont(
                        script='Hans',
                        typeface='等线'
                    ),
                    CtSupplementalFont(
                        script='Hant',
                        typeface='新細明體'
                    ),
                    CtSupplementalFont(
                        script='Arab',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Hebr',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Thai',
                        typeface='Cordia New'
                    ),
                    CtSupplementalFont(
                        script='Ethi',
                        typeface='Nyala'
                    ),
                    CtSupplementalFont(
                        script='Beng',
                        typeface='Vrinda'
                    ),
                    CtSupplementalFont(
                        script='Gujr',
                        typeface='Shruti'
                    ),
                    CtSupplementalFont(
                        script='Khmr',
                        typeface='DaunPenh'
                    ),
                    CtSupplementalFont(
                        script='Knda',
                        typeface='Tunga'
                    ),
                    CtSupplementalFont(
                        script='Guru',
                        typeface='Raavi'
                    ),
                    CtSupplementalFont(
                        script='Cans',
                        typeface='Euphemia'
                    ),
                    CtSupplementalFont(
                        script='Cher',
                        typeface='Plantagenet Cherokee'
                    ),
                    CtSupplementalFont(
                        script='Yiii',
                        typeface='Microsoft Yi Baiti'
                    ),
                    CtSupplementalFont(
                        script='Tibt',
                        typeface='Microsoft Himalaya'
                    ),
                    CtSupplementalFont(
                        script='Thaa',
                        typeface='MV Boli'
                    ),
                    CtSupplementalFont(
                        script='Deva',
                        typeface='Mangal'
                    ),
                    CtSupplementalFont(
                        script='Telu',
                        typeface='Gautami'
                    ),
                    CtSupplementalFont(
                        script='Taml',
                        typeface='Latha'
                    ),
                    CtSupplementalFont(
                        script='Syrc',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Orya',
                        typeface='Kalinga'
                    ),
                    CtSupplementalFont(
                        script='Mlym',
                        typeface='Kartika'
                    ),
                    CtSupplementalFont(
                        script='Laoo',
                        typeface='DokChampa'
                    ),
                    CtSupplementalFont(
                        script='Sinh',
                        typeface='Iskoola Pota'
                    ),
                    CtSupplementalFont(
                        script='Mong',
                        typeface='Mongolian Baiti'
                    ),
                    CtSupplementalFont(
                        script='Viet',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Uigh',
                        typeface='Microsoft Uighur'
                    ),
                    CtSupplementalFont(
                        script='Geor',
                        typeface='Sylfaen'
                    ),
                    CtSupplementalFont(
                        script='Armn',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Bugi',
                        typeface='Leelawadee UI'
                    ),
                    CtSupplementalFont(
                        script='Bopo',
                        typeface='Microsoft JhengHei'
                    ),
                    CtSupplementalFont(
                        script='Java',
                        typeface='Javanese Text'
                    ),
                    CtSupplementalFont(
                        script='Lisu',
                        typeface='Segoe UI'
                    ),
                    CtSupplementalFont(
                        script='Mymr',
                        typeface='Myanmar Text'
                    ),
                    CtSupplementalFont(
                        script='Nkoo',
                        typeface='Ebrima'
                    ),
                    CtSupplementalFont(
                        script='Olck',
                        typeface='Nirmala UI'
                    ),
                    CtSupplementalFont(
                        script='Osma',
                        typeface='Ebrima'
                    ),
                    CtSupplementalFont(
                        script='Phag',
                        typeface='Phagspa'
                    ),
                    CtSupplementalFont(
                        script='Syrn',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Syrj',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Syre',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Sora',
                        typeface='Nirmala UI'
                    ),
                    CtSupplementalFont(
                        script='Tale',
                        typeface='Microsoft Tai Le'
                    ),
                    CtSupplementalFont(
                        script='Talu',
                        typeface='Microsoft New Tai Lue'
                    ),
                    CtSupplementalFont(
                        script='Tfng',
                        typeface='Ebrima'
                    ),
                ]
            ),
            name='Office'
        ),
        fmt_scheme=CtStyleMatrix(
            fill_style_lst=CtFillStyleList(
                choice=[
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.LumMod(
                                                val=110000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=105000
                                            ),
                                            CtSchemeColor.Tint(
                                                val=67000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.LumMod(
                                                val=105000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=103000
                                            ),
                                            CtSchemeColor.Tint(
                                                val=73000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=50000
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.LumMod(
                                                val=105000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=109000
                                            ),
                                            CtSchemeColor.Tint(
                                                val=81000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=5400000,
                            scaled=False
                        ),
                        rot_with_shape=True
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.SatMod(
                                                val=103000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=102000
                                            ),
                                            CtSchemeColor.Tint(
                                                val=94000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.SatMod(
                                                val=110000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=100000
                                            ),
                                            CtSchemeColor.Shade(
                                                val=100000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=50000
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.LumMod(
                                                val=99000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=120000
                                            ),
                                            CtSchemeColor.Shade(
                                                val=78000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=5400000,
                            scaled=False
                        ),
                        rot_with_shape=True
                    ),
                ]
            ),
            ln_style_lst=CtLineStyleList(
                ln=[
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        round_or_bevel_or_miter=CtLineJoinMiterProperties(
                            lim=800000
                        ),
                        w=6350,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        round_or_bevel_or_miter=CtLineJoinMiterProperties(
                            lim=800000
                        ),
                        w=12700,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        round_or_bevel_or_miter=CtLineJoinMiterProperties(
                            lim=800000
                        ),
                        w=19050,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                ]
            ),
            effect_style_lst=CtEffectStyleList(
                effect_style=[
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(

                        )
                    ),
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(

                        )
                    ),
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSrgbColor(
                                    choice=[
                                        CtSrgbColor.Alpha(
                                            val=63000
                                        ),
                                    ],
                                    val=b'\x00\x00\x00'
                                ),
                                blur_rad=57150,
                                dist=19050,
                                dir=5400000,
                                algn=StRectAlignment.CTR,
                                rot_with_shape=False
                            )
                        )
                    ),
                ]
            ),
            bg_fill_style_lst=CtBackgroundFillStyleList(
                choice=[
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            choice=[
                                CtSchemeColor.Tint(
                                    val=95000
                                ),
                                CtSchemeColor.SatMod(
                                    val=170000
                                ),
                            ],
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=93000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=150000
                                            ),
                                            CtSchemeColor.Shade(
                                                val=98000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=102000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=98000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=130000
                                            ),
                                            CtSchemeColor.Shade(
                                                val=90000
                                            ),
                                            CtSchemeColor.LumMod(
                                                val=103000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=50000
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=63000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=120000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=5400000,
                            scaled=False
                        ),
                        rot_with_shape=True
                    ),
                ]
            ),
            name='Office'
        )
    ),
    object_defaults=CtObjectStyleDefaults(

    ),
    extra_clr_scheme_lst=CtColorSchemeList(

    ),
    ext_lst=CtOfficeArtExtensionList(
        ext=[
            CtOfficeArtExtension(
                any_element=[
                    AnyElement(
                        qname='{http://schemas.microsoft.com/office/thememl/2012/main}themeFamily',
                        text='',
                        attributes={
                            'name': 'Office Theme',
                            'id': '{62F939B6-93AF-4DB8-9C6B-D6C7DFDC589F}',
                            'vid': '{4A3C46E8-61CC-4603-A589-7422A47A8E4A}',
                        }
                    ),
                ],
                uri='{05A4C25C-085E-4340-85A3-A5531E510DB2}'
            ),
        ]
    ),
    name='Office Theme'
)
