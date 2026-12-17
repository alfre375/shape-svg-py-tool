# Licence
By contributing to this repository, you licence those contributions under the MIT licence, which is included in `LICENCE.md`.

# AI Usage
You may not submit any contributions to this repository that are generated with Artificial Intelligence. See `AGENTS.md` for more information.

# How To Contribute
## Adding Shape Types
If you would like to add a shape type, create a new python file in the shapes directory. Then, make a generate, a generate_full, and a find_values function in that file. The generate function should generate the points as a list of tuples of one float for the x and one float for the y as (x, y). The generate function may take any variables that are needed, but should not take the arguments that are put into the `main.py` directly. The find_values should take the arguments that are put into the `main.py` file (`sys.argv[1:]` is what is used to get this), then the width of the canvas, then the height of the canvas. The find_values should return all of the arguments taken by the generate function in the same order in the form of a tuple. The generate_full function should take the same arguments as find_values in the same order, then should call find_values with those arguments, then should take the result of find_values, extract the values from the tuple, and pass the values into the generate function, and then return the result of the generate function. Once you have that file completed, add an `elif` for your shape name in the last conditional block set in the `main.py` file. Its condition should be that `shape` should equal some value that briefly and in kebab case describes your shape. If the condition is true, the program should then import your new file and then run the generate_full function of your file with the params as `params, canvas_w, canvas_h` and put the result of that function into the `points` variable. Then, document your shape appropriately in the `README.md` file.

# Fork Reminder
Remember that if your contribution is not accepted, you can still fork the repository. This is free software licensed under the MIT licence (see `LICENCE.md`).