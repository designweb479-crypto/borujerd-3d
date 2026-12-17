# headless render of a frame range on a CPU runner; writes PNG frames
import bpy, sys
a = sys.argv[sys.argv.index('--')+1:]
s, e, out = int(a[0]), int(a[1]), a[2]
res = a[3] if len(a) > 3 else '1920x1080'; spp = int(a[4]) if len(a) > 4 else 96
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
w, h = map(int, res.split('x')); sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
sc.cycles.samples = spp; sc.cycles.use_adaptive_sampling = True; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.render.use_persistent_data = True
sc.frame_start, sc.frame_end = s, e
sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = out + '/f_'
bpy.ops.render.render(animation=True)
