def get_polygon(points: list[tuple], fill: str = 'white'):
    points_str_list: list[str] = []
    for point in points:
        x, y = point
        points_str_list.append(f'{x},{y}')
    points_str: str = ' '.join(points_str_list)
    return f'<polygon points="{points_str}" fill="{fill}"/>'