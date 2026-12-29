Last updated: 2026-12-05

# مكتبة pytransform3d للغة APL

مكتبة pytransform3d للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytransform3d`.

## التثبيت

```
عمار مكتبة تحميل pytransform3d
```

أو من داخل مشروعك:

```apl
استورد pytransform3d
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytransform3d`، فلازم تكون متسطبة:

```
pip install pytransform3d
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيترانسفورم_3_د_كاميرا_بلوت_كاميرا` | `pytransform3d.camera.plot_camera` | دالة |
| `بيترانسفورم_3_د_كاميرا_سينسور_2_يمج` | `pytransform3d.camera.sensor2img` | دالة |
| `بيترانسفورم_3_د_كاميرا_كام_2_سينسور` | `pytransform3d.camera.cam2sensor` | دالة |
| `بيترانسفورم_3_د_كاميرا_ماك_ورلد_جريد` | `pytransform3d.camera.make_world_grid` | دالة |
| `بيترانسفورم_3_د_كاميرا_ماك_ورلد_سطر` | `pytransform3d.camera.make_world_line` | دالة |
| `بيترانسفورم_3_د_كاميرا_ورلد_2_يماج` | `pytransform3d.camera.world2image` | دالة |
| `بيترانسفورم_3_د_كورديناتيس_سفيريكال_فروم_سيليندريكال` | `pytransform3d.coordinates.spherical_from_cylindrical` | دالة |
| `بيترانسفورم_3_د_كورديناتيس_سفيريكال_فروم_كارتيسيان` | `pytransform3d.coordinates.spherical_from_cartesian` | دالة |
| `بيترانسفورم_3_د_كورديناتيس_سيليندريكال_فروم_سفيريكال` | `pytransform3d.coordinates.cylindrical_from_spherical` | دالة |
| `بيترانسفورم_3_د_كورديناتيس_سيليندريكال_فروم_كارتيسيان` | `pytransform3d.coordinates.cylindrical_from_cartesian` | دالة |
| `بيترانسفورم_3_د_كورديناتيس_كارتيسيان_فروم_سفيريكال` | `pytransform3d.coordinates.cartesian_from_spherical` | دالة |
| `بيترانسفورم_3_د_كورديناتيس_كارتيسيان_فروم_سيليندريكال` | `pytransform3d.coordinates.cartesian_from_cylindrical` | دالة |
| `بيترانسفورم_3_د_وردف_بارس_وردف` | `pytransform3d.urdf.parse_urdf` | دالة |
| `بيترانسفورم_3_د_وردف_بوكس` | `pytransform3d.urdf.Box` | دالة |
| `بيترانسفورم_3_د_وردف_بوكس_بارس` | `pytransform3d.urdf.Box.parse` | دالة |
| `بيترانسفورم_3_د_وردف_بوكس_بلوت` | `pytransform3d.urdf.Box.plot` | دالة |
| `بيترانسفورم_3_د_وردف_جوينت` | `pytransform3d.urdf.Joint` | دالة |
| `بيترانسفورم_3_د_وردف_جيوميتري` | `pytransform3d.urdf.Geometry` | دالة |
| `بيترانسفورم_3_د_وردف_جيوميتري_بارس` | `pytransform3d.urdf.Geometry.parse` | دالة |
| `بيترانسفورم_3_د_وردف_جيوميتري_بلوت` | `pytransform3d.urdf.Geometry.plot` | دالة |
| `بيترانسفورم_3_د_وردف_سفير` | `pytransform3d.urdf.Sphere` | دالة |
| `بيترانسفورم_3_د_وردف_سفير_بارس` | `pytransform3d.urdf.Sphere.parse` | دالة |
| `بيترانسفورم_3_د_وردف_سفير_بلوت` | `pytransform3d.urdf.Sphere.plot` | دالة |
| `بيترانسفورم_3_د_وردف_سيليندير` | `pytransform3d.urdf.Cylinder` | دالة |
| `بيترانسفورم_3_د_وردف_سيليندير_بارس` | `pytransform3d.urdf.Cylinder.parse` | دالة |
| `بيترانسفورم_3_د_وردف_سيليندير_بلوت` | `pytransform3d.urdf.Cylinder.plot` | دالة |
| `بيترانسفورم_3_د_وردف_لينك` | `pytransform3d.urdf.Link` | دالة |
| `بيترانسفورم_3_د_وردف_ميش` | `pytransform3d.urdf.Mesh` | دالة |
| `بيترانسفورم_3_د_وردف_ميش_بارس` | `pytransform3d.urdf.Mesh.parse` | دالة |
| `بيترانسفورم_3_د_وردف_ميش_بلوت` | `pytransform3d.urdf.Mesh.plot` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_استثناء` | `pytransform3d.urdf.UrdfException` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير` | `pytransform3d.urdf.UrdfTransformManager` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_أضف_جوينت` | `pytransform3d.urdf.UrdfTransformManager.add_joint` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_بلوت_فيسوالس` | `pytransform3d.urdf.UrdfTransformManager.plot_visuals` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_بلوت_كوليسيون_وبجيكتس` | `pytransform3d.urdf.UrdfTransformManager.plot_collision_objects` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_جلب_جوينت_ليميتس` | `pytransform3d.urdf.UrdfTransformManager.get_joint_limits` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_حمّل_وردف` | `pytransform3d.urdf.UrdfTransformManager.load_urdf` | دالة |
| `بيترانسفورم_3_د_وردف_وردف_ترانسفورم_ماناجير_ضبط_جوينت` | `pytransform3d.urdf.UrdfTransformManager.set_joint` | دالة |
| `بيترانسفورم_3_د_وردف_ينيتياليز_وردف_ترانسفورم_ماناجير` | `pytransform3d.urdf.initialize_urdf_transform_manager` | دالة |
