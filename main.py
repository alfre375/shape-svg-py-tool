import sys
import svgtool

params = sys.argv[1:]
shape = ''
canvas_w = 0
canvas_h = 0

if len(params) <= 0:
    shape = input('Please specify a shape: ').lower()
else:
    shape = params[0].lower()
    print('Shape set to: ' + shape)

if len(params) <= 1:
    canvas_w = input('Please specify a canvas width (horizontal): ')
else:
    canvas_w = params[1]
    print('Canvas width set to: ' + canvas_w)

try:
    canvas_w = float(canvas_w)
except Exception:
    print('Canvas width is not a valid positive float. Use a valid positive float. Aborting.')
    exit(1)

if canvas_w <= 0:
    print('Canvas width is too small. Aborting.')
    exit(1)

if len(params) <= 2:
    canvas_h = input('Please specify a canvas height (vertical): ')
else:
    canvas_h = params[2]
    print('Canvas height set to: ' + canvas_h)

try:
    canvas_h = float(canvas_h)
except Exception:
    print('Canvas height is not a valid positive float. Use a valid positive float. Aborting.')
    exit(1)

if canvas_h <= 0:
    print('Canvas height is too small. Aborting.')
    exit(1)

points: list[tuple] = []
if shape == 'star-basic':
    import shapes.starbasic as starbasic
    points = starbasic.generate_full(params, canvas_w, canvas_h)
else:
    print('Invalid shape. Aborting.')
    exit(1)

print('Final result below:\n' + svgtool.get_polygon(points))