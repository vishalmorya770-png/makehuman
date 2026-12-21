import sys, runpy, bpy
p = sys.argv[1]; sys.argv = ['blender', '--'] + sys.argv[2:]
runpy.run_path(p, run_name='__main__')
