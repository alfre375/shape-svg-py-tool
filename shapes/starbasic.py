import math as maths

def find_values(args: str, canw: float, canh: float):
    # Identify centrepoint of star
    cenx = ceny = 0
    if len(args) <= 3:
        cenx = input('Please specify a centre X: ')
    else:
        cenx = args[3]
        print('Centre X set to: ' + cenx)

    if cenx == ':':
        cenx = canw/2
        print('Centre X updated to: ' + str(cenx))
        
    if len(args) <= 4:
        ceny = input('Please specify a centre Y: ')
    else:
        ceny = args[4]
        print('Centre Y set to: ' + ceny)

    if ceny == ':':
        ceny = canh/2
        print('Centre Y updated to: ' + str(ceny))

    try:
        ceny = float(ceny)
        cenx = float(cenx)
    except Exception:
        print('Either ceny or cenx is not a valid float (set each to : for setting that one to the centre of that axis). Aborting.')
        exit(1)

    # Identify the number of points on the outer ring
    outer_point_ct = 0
    if len(args) <= 5:
        outer_point_ct = input('Please specify the number of points on the outer ring: ')
    else:
        outer_point_ct = args[5]
        print('Outer point count set to: ' + outer_point_ct)

    if outer_point_ct == ':':
        outer_point_ct = 5

    try:
        outer_point_ct = int(outer_point_ct)
        if outer_point_ct <= 0: raise Exception
    except Exception:
        print('Outer point count is not a valid positive integer. Set it to : for the default value, which is 5, or use a valid positive integer. Aborting.')
        exit(1)

    # Find the outer radius
    outer_radius = 0
    if len(args) <= 6:
        outer_radius = input('Please specify the outer radius: ')
    else:
        outer_radius = args[6]
        print('Outer radius set to: ' + outer_radius)

    try:
        outer_radius = float(outer_radius)
        if outer_radius <= 0: raise Exception
    except Exception:
        print('Outer radius is not a valid positive float. Use a valid positive float. Aborting.')
        exit(1)

    # Find the inner radius
    inner_radius = 0
    if len(args) <= 7:
        inner_radius = input('Please specify the inner radius: ')
    else:
        inner_radius = args[7]
        print('Inner radius set to: ' + inner_radius)

    try:
        inner_radius = float(inner_radius)
        if inner_radius <= 0: raise Exception
    except Exception:
        print('Inner radius is not a valid positive float. Use a valid positive float. Aborting.')
        exit(1)

    return (cenx, ceny, outer_point_ct, outer_radius, inner_radius)

def generate_full(args: str, canw: float, canh: float):
    cenx, ceny, outer_point_ct, outer_radius, inner_radius = find_values(args, canw, canh)
    return generate(cenx, ceny, outer_point_ct, outer_radius, inner_radius)

def generate(cenx: float, ceny: float, outer_point_ct: int, outer_radius: float, inner_radius: float, start_angle: float = 0) -> list[tuple]:
    current_angle = start_angle - maths.pi/2
    # Identify how much to add to the degree count.
    add = (2 * maths.pi / outer_point_ct) / 2

    # And now find the points
    points: list[tuple] = []

    i = 0
    while i < outer_point_ct:
        # Outer point first
        x = outer_radius * maths.cos(current_angle) + cenx
        y = outer_radius * maths.sin(current_angle) + ceny
        points.append((x, y))
        current_angle += add

        # Then inner point
        x = inner_radius * maths.cos(current_angle) + cenx
        y = inner_radius * maths.sin(current_angle) + ceny
        points.append((x, y))
        current_angle += add

        # Increment the value of i
        i += 1

    return points