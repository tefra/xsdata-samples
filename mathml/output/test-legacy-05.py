from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn


obj = Math(
    choice=[
        Mn(
            content=[
                '0',
            ]
        ),
    ],
    mode_attribute='inline',
    macros='data:,latex'
)
