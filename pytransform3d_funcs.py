"""مولّد تلقائياً — مكتبة pytransform3d لـ APL.

مكتبة pytransform3d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytransform3d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTRANSFORM3D_FUNCS = {
    "بيترانسفورم_3_د_كاميرا_بلوت_كاميرا": "pytransform3d.camera.plot_camera",
    "بيترانسفورم_3_د_كاميرا_سينسور_2_يمج": "pytransform3d.camera.sensor2img",
    "بيترانسفورم_3_د_كاميرا_كام_2_سينسور": "pytransform3d.camera.cam2sensor",
    "بيترانسفورم_3_د_كاميرا_ماك_ورلد_جريد": "pytransform3d.camera.make_world_grid",
    "بيترانسفورم_3_د_كاميرا_ماك_ورلد_سطر": "pytransform3d.camera.make_world_line",
    "بيترانسفورم_3_د_كاميرا_ورلد_2_يماج": "pytransform3d.camera.world2image",
    "بيترانسفورم_3_د_كورديناتيس_سفيريكال_فروم_سيليندريكال": "pytransform3d.coordinates.spherical_from_cylindrical",
    "بيترانسفورم_3_د_كورديناتيس_سفيريكال_فروم_كارتيسيان": "pytransform3d.coordinates.spherical_from_cartesian",
    "بيترانسفورم_3_د_كورديناتيس_سيليندريكال_فروم_سفيريكال": "pytransform3d.coordinates.cylindrical_from_spherical",
    "بيترانسفورم_3_د_كورديناتيس_سيليندريكال_فروم_كارتيسيان": "pytransform3d.coordinates.cylindrical_from_cartesian",
    "بيترانسفورم_3_د_كورديناتيس_كارتيسيان_فروم_سفيريكال": "pytransform3d.coordinates.cartesian_from_spherical",
    "بيترانسفورم_3_د_كورديناتيس_كارتيسيان_فروم_سيليندريكال": "pytransform3d.coordinates.cartesian_from_cylindrical",
    "بيترانسفورم_3_د_وردف_بارس_وردف": "pytransform3d.urdf.parse_urdf",
    "بيترانسفورم_3_د_وردف_بوكس": "pytransform3d.urdf.Box",
    "بيترانسفورم_3_د_وردف_بوكس_بارس": "pytransform3d.urdf.Box.parse",
    "بيترانسفورم_3_د_وردف_بوكس_بلوت": "pytransform3d.urdf.Box.plot",
    "بيترانسفورم_3_د_وردف_جوينت": "pytransform3d.urdf.Joint",
    "بيترانسفورم_3_د_وردف_جيوميتري": "pytransform3d.urdf.Geometry",
    "بيترانسفورم_3_د_وردف_جيوميتري_بارس": "pytransform3d.urdf.Geometry.parse",
    "بيترانسفورم_3_د_وردف_جيوميتري_بلوت": "pytransform3d.urdf.Geometry.plot",
    "بيترانسفورم_3_د_وردف_سفير": "pytransform3d.urdf.Sphere",
    "بيترانسفورم_3_د_وردف_سفير_بارس": "pytransform3d.urdf.Sphere.parse",
    "بيترانسفورم_3_د_وردف_سفير_بلوت": "pytransform3d.urdf.Sphere.plot",
    "بيترانسفورم_3_د_وردف_سيليندير": "pytransform3d.urdf.Cylinder",
    "بيترانسفورم_3_د_وردف_سيليندير_بارس": "pytransform3d.urdf.Cylinder.parse",
    "بيترانسفورم_3_د_وردف_سيليندير_بلوت": "pytransform3d.urdf.Cylinder.plot",
    "بيترانسفورم_3_د_وردف_لينك": "pytransform3d.urdf.Link",
    "بيترانسفورم_3_د_وردف_ميش": "pytransform3d.urdf.Mesh",
    "بيترانسفورم_3_د_وردف_ميش_بارس": "pytransform3d.urdf.Mesh.parse",
    "بيترانسفورم_3_د_وردف_ميش_بلوت": "pytransform3d.urdf.Mesh.plot",
    "بيترانسفورم_3_د_وردف_وردف_استثناء": "pytransform3d.urdf.UrdfException",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير": "pytransform3d.urdf.UrdfTransformManager",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_أضف_جوينت": "pytransform3d.urdf.UrdfTransformManager.add_joint",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_بلوت_فيسوالس": "pytransform3d.urdf.UrdfTransformManager.plot_visuals",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_بلوت_كوليسيون_وبجيكتس": "pytransform3d.urdf.UrdfTransformManager.plot_collision_objects",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_جلب_جوينت_ليميتس": "pytransform3d.urdf.UrdfTransformManager.get_joint_limits",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_حمّل_وردف": "pytransform3d.urdf.UrdfTransformManager.load_urdf",
    "بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_ضبط_جوينت": "pytransform3d.urdf.UrdfTransformManager.set_joint",
    "بيترانسفورم_3_د_وردف_ينيتياليز_وردف_ترانسفورم_ماناجير": "pytransform3d.urdf.initialize_urdf_transform_manager",
}

PYTRANSFORM3D_CONSTS = {
}

IMPORT_MODULES = ['pytransform3d', 'pytransform3d.camera', 'pytransform3d.coordinates', 'pytransform3d.urdf']
IMPORT_CHECK = r"(?<![\w.])(?:pytransform3d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTRANSFORM3D_HELP = [
    "# pytransform3d - مكتبة pytransform3d للغة APL",
]

_PYTRANSFORM3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytransform3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTRANSFORM3D_CONSTS:
        return PYTRANSFORM3D_CONSTS[word]
    if word in PYTRANSFORM3D_FUNCS:
        return PYTRANSFORM3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTRANSFORM3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTRANSFORM3D_TOKEN.sub(_pytransform3d_replace, text)
