"""Environment library. Each builder creates a complete, story-ready location at real scale and returns an Env with:
  env.spots   named character/prop positions {name: ((x, y, z_floor), facing_deg)} - interaction points
  env.props   {name: prop_root}
  env.bounds  ((xmin, ymin), (xmax, ymax)) interior camera-safe area (camera director keeps cameras inside)
  env.light   default lighting preset name (studio.lighting)
  env.cams    reusable camera anchors {name: (location, look_at, lens)}

    from studio import environments as E
    env = E.build('kitchen')

Rooms are closed boxes (floor, 4 walls, ceiling) so lighting and reflections are believable from any angle.
Builders: bedroom, bathroom, kitchen, restaurant, elevator, prison, desert, street, hospital, laboratory, office,
living_room, landscape, road, car_interior, diagram_void."""
import math, random, bpy
from mathutils import Vector
from . import props as P, materials as M
from .core import empty

BUILDERS = {}


def env(fn):
    BUILDERS[fn.__name__] = fn
    return fn


class Env:
    def __init__(self, name):
        self.name = name; self.spots = {}; self.props = {}; self.bounds = ((-5, -5), (5, 5)); self.light = 'indoor_warm'
        self.cams = {}; self.floor_z = 0.0; self.interior = True; self.walls = []

    def spot(self, name):
        return self.spots[name]

    def clamp(self, p, margin=0.15):
        (x0, y0), (x1, y1) = self.bounds
        return Vector((min(max(p[0], x0 + margin), x1 - margin), min(max(p[1], y0 + margin), y1 - margin), p[2]))


def build(name, **kw):
    if name not in BUILDERS:
        raise KeyError(f'MISSING ENVIRONMENT "{name}". Available: {sorted(BUILDERS)}')
    e = BUILDERS[name](**kw)
    e.name = name
    bpy.context.scene['vcv_environment'] = name
    return e


def room(e, w, d, h=2.7, floor='wood_floor', wall='wall_paint', ceiling='wall_paint', skirting=True, back_wall=None):
    """closed room centred at the origin, floor at z=0. Front wall is at -y (camera usually looks toward +y)."""
    t = 0.12
    P.box('Floor', (w + 2 * t, d + 2 * t, t), (0, 0, -t / 2), floor, None, 0)
    P.box('Ceiling', (w + 2 * t, d + 2 * t, t), (0, 0, h + t / 2), ceiling, None, 0)
    walls = [('Wall_back', (w + 2 * t, t, h), (0, d / 2 + t / 2, h / 2), back_wall or wall),
             ('Wall_front', (w + 2 * t, t, h), (0, -d / 2 - t / 2, h / 2), wall),
             ('Wall_left', (t, d, h), (-w / 2 - t / 2, 0, h / 2), wall),
             ('Wall_right', (t, d, h), (w / 2 + t / 2, 0, h / 2), wall)]
    for n, s, l, m in walls:
        e.walls.append(P.box(n, s, l, m, None, 0))
    if skirting:
        sk = 'plastic_white'
        P.box('Skirt_back', (w, 0.015, 0.09), (0, d / 2 - 0.008, 0.045), sk, None, 0.002)
        P.box('Skirt_left', (0.015, d, 0.09), (-w / 2 + 0.008, 0, 0.045), sk, None, 0.002)
        P.box('Skirt_right', (0.015, d, 0.09), (w / 2 - 0.008, 0, 0.045), sk, None, 0.002)
    e.bounds = ((-w / 2, -d / 2), (w / 2, d / 2)); e.size = (w, d, h)
    return e


def add(e, kind, name, loc, rot_z=0.0, **kw):
    rt = P.make(kind, name, loc, rot_z, **kw); e.props[name] = rt
    return rt


# ------------------------------------------------------------------ interiors
@env
def kitchen(variant='warm'):
    # variant 'warm' (reference-matched, v3 default): deeper walls, teal cabinets, wood tops -> richer, less white frame
    warm = variant != 'modern_white'
    wall = M.get('paint', color='#b98f6a') if warm else 'wall_paint'
    e = Env('kitchen'); room(e, 4.6, 4.4, 2.7, 'wood_floor', wall, back_wall=M.get('paint', color='#8f5a3c' if warm else '#cdb79a'))
    body = '#2f6f73' if warm else '#e9e5dc'; top = 'wood_light' if warm else 'granite'
    # L-shaped counter along the back wall and the right wall
    add(e, 'counter', 'Counter', (-0.3, 2.2 - 0.31, 0), w=3.4, body=body, top=top)
    add(e, 'counter', 'CounterR', (2.3 - 0.31, -0.2, 0), -90, w=2.2, upper=False, body=body, top=top)
    s = add(e, 'sink', 'Sink', (-0.9, 1.78, 0.92))
    add(e, 'stove', 'Stove', (0.6, 1.8, 0.9))
    add(e, 'kettle', 'Kettle', (0.75, 1.75, 0.92))
    add(e, 'fridge', 'Fridge', (-1.9, 1.85, 0), 0)
    add(e, 'plant', 'Plant', (-2.0, -1.8, 0), h=1.0)
    add(e, 'window', 'WindowL', (-2.3 - 0.06, 0.2, 0), 90, w=1.4, h=1.2, sill=1.0, power=180.0)
    add(e, 'ceiling_light', 'Ceil1', (0, 0.4, 2.7), power=140.0)
    add(e, 'ceiling_light', 'Ceil2', (0, -1.2, 2.7), power=90.0, style='pendant')
    # island / dining table with stools
    add(e, 'table', 'Island', (0.2, 0.25, 0), w=1.5, d=0.8, h=0.92, top='granite', legs=M.get('plastic', color='#e9e5dc'))
    add(e, 'stool', 'Stool1', (-0.25, -0.3, 0)); add(e, 'stool', 'Stool2', (0.65, -0.3, 0))
    # clutter on the counters (visual density like the references)
    add(e, 'plate', 'Plate1', (-1.4, 1.75, 0.92), food='#d9a441')
    add(e, 'mug', 'Mug1', (0.0, 1.7, 0.92))
    add(e, 'bottle', 'Bottle', (0.55, 0.35, 0.92))
    g = add(e, 'glass', 'Glass', (0.05, 0.18, 0.92), fill=0.8)
    add(e, 'glass', 'Glass2', (-0.35, 1.65, 0.92), fill=0.3)
    add(e, 'clock', 'Clock', (-0.9, -2.2 + 0.03, 2.1), 180)
    add(e, 'picture', 'Pic', (2.25, 1.0, 1.6), -90, color='#c77d3a')
    for i, (x, c) in enumerate(((-1.6, '#b33a2b'), (-1.45, '#e3c34a'), (-1.3, '#3c7a3a'))):
        P.cyl(f'Jar{i}', 0.045, 0.14, (x, 1.95, 0.92), M.glass(f'jar{i}', '#f2efe6', 0.1))
        P.cyl(f'JarC{i}', 0.04, 0.07, (x, 1.95, 0.93), M.get('food', color=c))
    e.spots = {'counter': ((0.1, 1.2, 0), 0), 'island_front': ((0.2, -0.45, 0), 180), 'island_side': ((1.2, 0.25, 0), 90),
               'sink': ((-0.9, 1.25, 0), 0), 'fridge': ((-1.9, 1.0, 0), 0), 'door': ((1.5, -1.8, 0), 180),
               'center': ((0, -0.6, 0), 0)}
    e.light = 'indoor_warm'
    e.cams = {'wide': ((1.9, -2.0, 1.7), (0, 0.6, 1.0), 24), 'island': ((0.2, -1.6, 1.4), (0.2, 0.25, 1.1), 35)}
    return e


@env
def bedroom():
    e = Env('bedroom'); room(e, 4.2, 4.6, 2.7, 'wood_floor', M.get('paint', color='#9fb3c4'))
    add(e, 'bed', 'Bed', (0, 1.2, 0)); add(e, 'nightstand', 'NightL', (-1.1, 2.0, 0)); add(e, 'nightstand', 'NightR', (1.1, 2.0, 0))
    add(e, 'lamp', 'LampL', (-1.1, 2.0, 0.55)); add(e, 'lamp', 'LampR', (1.1, 2.0, 0.55))
    add(e, 'wardrobe', 'Wardrobe', (-1.65, -1.3, 0), 90); add(e, 'rug', 'Rug', (0, -0.3, 0))
    add(e, 'window', 'Window', (2.1 + 0.06, 0.0, 0), -90, power=140.0); add(e, 'picture', 'Pic', (0, 2.29, 1.65), 0)
    add(e, 'shelf', 'Shelf', (1.7, -1.6, 0), -90, h=1.6); add(e, 'ceiling_light', 'Ceil', (0, 0, 2.7), power=80.0)
    add(e, 'phone', 'Phone', (1.05, 1.95, 0.55))
    e.spots = {'bed_sit': ((0, -0.1, 0), 180), 'bed_lie': ((0, 1.0, 0.6), 0), 'window': ((1.5, 0, 0), -90), 'door': ((1.2, -1.9, 0), 0)}
    e.light = 'indoor_warm'; return e


@env
def bathroom():
    e = Env('bathroom')
    room(e, 3.0, 3.2, 2.6, 'floor_checker', M.get('paint', color='#e8e2d6'))
    # tiled lower walls (wainscot)
    for n, s, l in (('Tile_back', (3.0, 0.02, 1.3), (0, 1.59, 0.65)), ('Tile_left', (0.02, 3.2, 1.3), (-1.49, 0, 0.65)),
                    ('Tile_right', (0.02, 3.2, 1.3), (1.49, 0, 0.65))):
        P.box(n, s, l, 'tile_green', None, 0)
    add(e, 'toilet', 'Toilet', (-0.6, 1.25, 0)); add(e, 'basin', 'Basin', (0.6, 1.4, 0)); add(e, 'mirror', 'Mirror', (0.6, 1.59, 1.45))
    add(e, 'window', 'Window', (-1.5 - 0.06, -0.3, 0), 90, w=0.8, h=0.8, sill=1.5, power=90.0)
    add(e, 'clock', 'Clock', (-0.6, 1.58, 2.05)); add(e, 'ceiling_light', 'Ceil', (0, 0, 2.6), power=70.0)
    P.cyl('Bin', 0.12, 0.3, (0.1, 1.35, 0), 'steel')
    e.spots = {'toilet': ((-0.6, 1.0, 0), 180), 'basin': ((0.6, 0.95, 0), 0), 'door': ((0.6, -1.2, 0), 0)}
    e.light = 'indoor_cool'; return e


@env
def living_room():
    e = Env('living_room'); room(e, 5.2, 5.0, 2.8, 'wood_floor', M.get('paint', color='#d9c9b0'))
    add(e, 'sofa', 'Sofa', (0, 1.6, 0)); add(e, 'rug', 'Rug', (0, 0.4, 0), w=2.6, l=1.8)
    add(e, 'table', 'CoffeeT', (0, 0.4, 0), w=1.0, d=0.55, h=0.42); add(e, 'plant', 'Plant', (2.2, 2.0, 0))
    add(e, 'shelf', 'Shelf', (-2.45, 0.5, 0), 90); add(e, 'window', 'Window', (2.6 + 0.06, 0.0, 0), -90, w=1.6, power=200.0)
    add(e, 'lamp', 'Lamp', (1.3, 2.0, 0.0), h=1.5); add(e, 'picture', 'Pic', (0, 2.45, 1.7), w=1.2, h=0.7)
    add(e, 'ceiling_light', 'Ceil', (0, 0, 2.8), power=70.0, style='pendant'); add(e, 'mug', 'Mug', (0.2, 0.4, 0.42))
    e.spots = {'sofa': ((0, 1.45, 0), 180), 'center': ((0, -0.6, 0), 0), 'window': ((2.0, 0, 0), -90)}
    e.light = 'indoor_warm'; return e


@env
def restaurant():
    e = Env('restaurant'); room(e, 7.0, 6.0, 3.0, M.get('checker_floor', c1='#e9dfcd', c2='#7a2e24', size=0.4, rough=0.3), 'wall_warm',
                              back_wall=M.get('wood', color='#7a4a2a', dark='#2a170b', plank=0.25, rough=0.4, floor=False))
    for i, (x, y) in enumerate(((-2, -0.8), (0.6, -0.8), (-2, 1.4), (0.6, 1.4))):
        add(e, 'table', f'T{i}', (x, y, 0), w=1.0, d=0.8, top=M.get('fabric', color='#f3efe6', rough=0.9, scale=400.0))
        add(e, 'chair', f'C{i}a', (x, y - 0.65, 0), 0); add(e, 'chair', f'C{i}b', (x, y + 0.65, 0), 180)
        add(e, 'plate', f'P{i}', (x - 0.2, y - 0.15, 0.76), food='#c9772f'); add(e, 'glass', f'G{i}', (x + 0.25, y - 0.1, 0.76))
        add(e, 'ceiling_light', f'L{i}', (x, y, 3.0), power=45.0, style='pendant', color='#ffd6a0')
    add(e, 'counter', 'Bar', (2.9, 0.3, 0), 90, w=3.5, body='#5a3820', top='marble', upper=False)
    add(e, 'plant', 'Plant', (-3.2, 2.6, 0)); add(e, 'window', 'Win', (-3.5 - 0.06, 0.2, 0), 90, w=2.0, power=150.0)
    e.spots = {'table': ((-2, -1.45, 0), 0), 'table_far': ((-2, 2.05, 0), 180), 'bar': ((2.2, 0.3, 0), -90), 'door': ((0, -2.6, 0), 0)}
    e.light = 'indoor_warm'; return e


@env
def elevator(floor_num=19):
    e = Env('elevator')
    room(e, 1.6, 1.5, 2.4, M.get('concrete', color='#4a4a4c', rough=0.5, stains=0.1), 'wood_panel', ceiling='steel')
    for sx in (-1, 1):
        P.box(f'Rail{sx}', (0.03, 1.2, 0.04), (sx * 0.77, 0, 0.95), 'chrome', None, 0.01)
    P.box('DoorL', (0.4, 0.05, 2.1), (-0.21, -0.73, 1.05), 'steel', None, 0.004)
    P.box('DoorR', (0.4, 0.05, 2.1), (0.21, -0.73, 1.05), 'steel', None, 0.004)
    add(e, 'elevator_panel', 'Panel', (0.7, -0.6, 0), -90)
    add(e, 'ceiling_light', 'Ceil', (0, 0, 2.4), w=1.2, power=110.0, color='#ffe2b8')
    P.box('Mirror', (0.02, 1.0, 1.1), (-0.79, 0.1, 1.45), 'chrome', None, 0)
    e.spots = {'center': ((0, 0.1, 0), 180), 'panel': ((0.35, -0.35, 0), -90), 'corner': ((-0.5, 0.45, 0), 180)}
    e.bounds = ((-0.8, -0.75), (0.8, 0.75)); e.light = 'indoor_warm'; return e


@env
def prison():
    e = Env('prison'); room(e, 3.0, 3.6, 2.8, 'concrete_floor', 'wall_prison', ceiling='concrete')
    add(e, 'cell_bars', 'Bars', (0, -1.7, 0), w=3.0)
    add(e, 'bunk', 'Bunk', (-0.95, 0.6, 0), 0); add(e, 'toilet', 'Toilet', (1.1, 1.4, 0), 0)
    add(e, 'ceiling_light', 'Ceil', (0, 0.3, 2.8), w=0.4, power=60.0, color='#e9f1ff')
    e.spots = {'bars': ((0.4, -1.3, 0), 180), 'bunk': ((-0.95, 0.0, 0), 180), 'center': ((0.3, 0.2, 0), 180)}
    e.bounds = ((-1.5, -3.5), (1.5, 1.8)); e.light = 'dramatic'
    # corridor outside the bars
    P.box('Corridor', (6, 3, 0.1), (0, -3.3, -0.05), 'concrete_floor', None, 0)
    P.box('CorrWall', (6, 0.12, 2.8), (0, -4.8, 1.4), 'wall_prison', None, 0)
    return e


@env
def hospital():
    e = Env('hospital'); room(e, 4.4, 4.8, 2.8, M.get('plastic', color='#c9d3d2', rough=0.25, coat=0.4), 'wall_hospital', ceiling='plastic_white')
    add(e, 'hospital_bed', 'Bed', (0, 0.9, 0)); add(e, 'iv_stand', 'IV', (0.8, 1.6, 0)); add(e, 'monitor', 'Monitor', (-0.85, 1.9, 0.9))
    P.box('MonStand', (0.4, 0.4, 0.9), (-0.85, 1.9, 0.45), 'plastic_white', None, 0.01)
    add(e, 'window', 'Window', (2.2 + 0.06, 0.6, 0), -90, w=1.6, power=160.0)
    add(e, 'ceiling_light', 'Ceil1', (0, 0.9, 2.8), w=1.0, power=150.0, color='#f2f8ff')
    add(e, 'ceiling_light', 'Ceil2', (0, -1.3, 2.8), w=1.0, power=100.0, color='#f2f8ff')
    add(e, 'chair', 'Chair', (1.4, -0.2, 0), 120); add(e, 'door', 'Door', (-1.2, -2.4, 0))
    e.spots = {'bed_side': ((0.75, 0.6, 0), 90), 'bed_lie': ((0, 0.9, 0.78), 0), 'door': ((-1.2, -1.8, 0), 0)}
    e.light = 'hospital'; return e


@env
def laboratory():
    e = Env('laboratory'); room(e, 6.0, 5.0, 3.0, M.get('plastic', color='#b8c0c4', rough=0.3, coat=0.3), 'wall_hospital', ceiling='plastic_white')
    add(e, 'lab_bench', 'Bench1', (0, 0.6, 0)); add(e, 'lab_bench', 'Bench2', (0, 2.0, 0), 180)
    add(e, 'monitor', 'Mon', (1.2, 0.75, 0.94), glow='#2ee6ff'); add(e, 'shelf', 'Shelf', (-2.9, 0.0, 0), 90)
    for i, y in enumerate((-1.0, 1.2)):
        add(e, 'ceiling_light', f'Ceil{i}', (0, y, 3.0), w=1.2, power=160.0, color='#eef6ff')
    e.spots = {'bench': ((0, -0.15, 0), 0), 'bench_side': ((1.4, 0.0, 0), 45)}
    e.light = 'indoor_cool'; return e


@env
def office():
    e = Env('office'); room(e, 5.0, 5.0, 2.8, M.get('fabric', color='#4b525b', rough=0.95, scale=120.0), M.get('paint', color='#e6e2da'))
    add(e, 'desk', 'Desk', (0, 1.2, 0)); add(e, 'office_chair', 'Chair', (0, 0.65, 0), 180); add(e, 'laptop', 'Laptop', (0, 1.15, 0.76))
    add(e, 'mug', 'Mug', (0.45, 1.2, 0.76)); add(e, 'plant', 'Plant', (2.1, 2.1, 0)); add(e, 'shelf', 'Shelf', (-2.4, 1.0, 0), 90)
    add(e, 'window', 'Window', (0.0, 2.5 + 0.06, 0), 180, w=2.4, h=1.5, power=220.0)
    add(e, 'ceiling_light', 'Ceil', (0, 0.5, 2.8), w=1.0, power=110.0, color='#f4f7ff')
    e.spots = {'desk_seat': ((0, 0.6, 0), 0), 'center': ((0, -0.5, 0), 0)}
    e.light = 'indoor_cool'; return e


# ------------------------------------------------------------------ exteriors
def _ground(name, size, mat, disp=0.0, sub=6):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=60, y_subdivisions=60, size=size)
    g = bpy.context.active_object; g.name = name; g.data.materials.append(M.get(mat) if isinstance(mat, str) else mat)
    if disp:
        tex = bpy.data.textures.new(name + 'tx', 'CLOUDS'); tex.noise_scale = size / 6
        d = g.modifiers.new('disp', 'DISPLACE'); d.texture = tex; d.strength = disp; d.mid_level = 0.5
    for p in g.data.polygons:
        p.use_smooth = True
    return g


@env
def desert(seed=3):
    e = Env('desert'); e.interior = False
    g = _ground('Dunes', 400, 'sand', 0.0)
    rnd = random.Random(seed)
    # big dunes in the distance, gentle ones near
    for i in range(14):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(25, 140)
        P.sphere(f'Dune{i}', rnd.uniform(10, 30), (math.cos(a) * r, math.sin(a) * r + 40, -rnd.uniform(4, 12)), 'sand', None,
                 (rnd.uniform(1.5, 3.0), rnd.uniform(0.8, 1.4), 0.5), 32)
    for i in range(18):
        P.make('rock', f'Rock{i}', (rnd.uniform(-12, 12), rnd.uniform(-4, 25), 0), seed=i, size=rnd.uniform(0.15, 0.7))
    add(e, 'car', 'Car', (2.2, 3.5, -0.08), 25)
    e.spots = {'center': ((0, 0, 0), 0), 'car_door': ((1.1, 3.0, 0), -65), 'car_shade': ((2.2, 5.9, 0), 180), 'far': ((-3, 12, 0), 180)}
    e.bounds = ((-200, -200), (200, 200)); e.light = 'desert'; return e


@env
def street():
    e = Env('street'); e.interior = False
    _ground('Lawn', 200, 'grass')
    P.box('Road', (8, 200, 0.06), (0, 0, 0.03), 'asphalt', None, 0)
    for sx in (-1, 1):
        P.box(f'Walk{sx}', (2.0, 200, 0.14), (sx * 5.0, 0, 0.07), 'concrete', None, 0.01)
        for i, y in enumerate(range(-30, 40, 12)):
            add(e, 'house', f'House{sx}{i}', (sx * 13, y, 0), 90 * sx, wall=['#e8dccb', '#d9e2e8', '#efe3c4', '#e3d1c9'][i % 4])
            add(e, 'tree', f'Tree{sx}{i}', (sx * 7.3, y + 5, 0))
            add(e, 'streetlight', f'Light{sx}{i}', (sx * 4.3, y + 2, 0), 90 * sx)
    for i in range(-30, 40, 3):
        P.box(f'Lane{i}', (0.12, 1.5, 0.005), (0, i, 0.065), M.emissive('lane', '#f2f2ea', 0.0), None, 0)
    add(e, 'car', 'Car', (2.0, 6, 0.06), 0, color='#8c1f1f')
    e.spots = {'sidewalk': ((4.8, 0, 0.14), 180), 'road': ((1.5, 0, 0.06), 180), 'lawn': ((8, -3, 0), 90)}
    e.bounds = ((-90, -90), (90, 90)); e.light = 'daylight'; return e


@env
def road():
    e = street(); e.name = 'road'; return e


@env
def landscape(seed=5):
    e = Env('landscape'); e.interior = False
    _ground('Meadow', 400, 'grass', 2.5)
    rnd = random.Random(seed)
    for i in range(40):
        add(e, 'tree', f'Tree{i}', (rnd.uniform(-60, 60), rnd.uniform(10, 120), 0), rnd.uniform(0, 360), h=rnd.uniform(4, 8))
    for i in range(12):
        P.make('rock', f'Rock{i}', (rnd.uniform(-10, 10), rnd.uniform(-3, 15), 0), seed=i + 50, size=rnd.uniform(0.2, 0.9),
               mat=M.get('concrete', color='#77766f', rough=0.9, stains=0.3))
    for i in range(6):
        P.sphere(f'Hill{i}', rnd.uniform(40, 80), (rnd.uniform(-200, 200), rnd.uniform(160, 260), -rnd.uniform(20, 35)),
                 M.get('grass', color='#5c7a3a'), None, (2.5, 1.2, 0.6), 32)
    e.spots = {'center': ((0, 0, 0), 0), 'far': ((0, 10, 0), 180)}
    e.bounds = ((-200, -200), (200, 200)); e.light = 'sunset'; return e


@env
def car_interior():
    e = Env('car_interior'); e.interior = True
    body = M.get('plastic', color='#2a2b2e', rough=0.5)
    P.box('CabinFloor', (1.6, 2.6, 0.05), (0, 0, 0), M.get('fabric', color='#222224', rough=0.95, scale=150.0), None, 0)
    P.box('Dash', (1.6, 0.5, 0.35), (0, -1.0, 0.75), body, None, 0.06)
    P.box('Roof', (1.6, 2.4, 0.04), (0, 0, 1.25), M.get('fabric', color='#bdb8ae', rough=0.95, scale=150.0), None, 0.02)
    for sx in (-1, 1):
        P.box(f'SeatBase{sx}', (0.55, 0.55, 0.12), (sx * 0.4, 0.1, 0.35), 'leather_tan', None, 0.04)
        P.box(f'SeatBack{sx}', (0.55, 0.12, 0.7), (sx * 0.4, 0.42, 0.75), 'leather_tan', None, 0.05)
        P.box(f'Door{sx}', (0.05, 2.0, 0.55), (sx * 0.8, 0, 0.55), body, None, 0.02)
        P.box(f'SideWin{sx}', (0.02, 1.6, 0.45), (sx * 0.81, 0, 1.0), M.glass(f'sw{sx}', '#c7d6e0', 0.05), None, 0)
    P.box('Windshield', (1.5, 0.02, 0.5), (0, -1.25, 1.02), M.glass('ws', '#c7d6e0', 0.05), None, 0).rotation_euler = (math.radians(-35), 0, 0)
    wheel = P.cyl('Wheel', 0.19, 0.03, (-0.4, -0.62, 0.92), 'rubber', None, 32, rot=(math.radians(70), 0, 0))
    P.box('Column', (0.05, 0.3, 0.05), (-0.4, -0.78, 0.85), body, None, 0.01).rotation_euler = (math.radians(-20), 0, 0)
    P.box('Screen', (0.25, 0.02, 0.15), (0.05, -0.82, 0.98), 'screen', None, 0.01)
    e.spots = {'driver': ((-0.4, 0.15, 0.0), 0), 'passenger': ((0.4, 0.15, 0.0), 0)}
    e.bounds = ((-0.75, -1.2), (0.75, 1.2)); e.light = 'daylight'; return e


@env
def diagram_void(color='#1f6fa6'):
    """the references' explanation space: seamless blue gradient + a slab for the character"""
    e = Env('diagram_void'); e.interior = False
    bpy.ops.mesh.primitive_plane_add(size=60); f = bpy.context.active_object; f.name = 'VoidFloor'
    f.data.materials.append(M.get('paint', color=color, rough=0.6))
    P.box('Slab', (1.6, 1.6, 0.12), (0, 0, 0.06), M.get('plastic', color='#d9dde2', rough=0.5), None, 0.02)
    e.spots = {'center': ((0, 0, 0.12), 0)}
    e.bounds = ((-30, -30), (30, 30)); e.light = 'diagram'; e.void_color = color; return e
