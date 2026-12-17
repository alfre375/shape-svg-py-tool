# Usage
To use this program, run the `main.py` file using a python interpreter. You must put the parameters in order. However, you can stop at any parameter and it will ask you the rest. When applicable, you can invoke the default value by writing `:` as the value. The global parameters are as follows:
- shape (currently only the `star-basic` shape is supported)
- canvas_width (this is the horizontal measure)
- canvas_height (this is the vertical measure)

Then, it depends on the shape. For a `star-basic`, the next parameters are:
centre_x (default value is half of the canvas width)
centre_y (default value is half of the canvas height)
outer_point_count (default value is 5)
outer_radius (the radius of the outside ring)
inner_radius (the radius of the inside ring)

The command will output an SVG polygon for the `star-basic` shape. However, note that that is not the only thing that the command outputs.