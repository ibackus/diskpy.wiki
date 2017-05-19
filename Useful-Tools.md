Highlights of useful tools/features in diskpy.  Refer to the docstrings of the functions for more information.  These are just a few of the available functions.

## utils
Module `diskpy.utils` containing utilities used by all of diskpy.
* `utils.configparser(...)`: Reads tipsy .param files and ChaNGa .director files and returns them as a `dict`.  Use in conjunction with `utils.configsave(...)`.
* `utils.configsave(...)`: Save a tipsy .param file or ChaNGa .director file
* `utils.logparser(...)`: parse a ChaNGa log file and return a dict of the runtime parameters used.
* `utils.deepreload(...)`: Can be useful for reloading sub-packages during development.  If using IPython, you should use `%load_ext autoreload`, `%autoreload 2` instead.

## ICgen
Module `diskpy.ICgen` for generating ICs for protoplanetary disks.
* `ICgen.IC`: The class for generating initial conditions for protoplanetary disks.  Initialize with `IC = diskpy.ICgen.IC()`
  * `IC.settings`: Contains the settings 
* `ICgen.load(...)`: Load an ICgen file.  Example:
  ```python
  # First cd into simulation directory, then load ICs:
  IC = diskpy.ICgen.load('IC.p')
* `ICgen.ICgen_settings.defaults()`: Echo default settings with descriptions of the settings

## global_settings
Settings used by diskpy
* `global_settings['max_particles']`: Maximum number of particles to use in ICgen calculations.  Calculating velocities very accurately probably doesn't need more than 10^6 particles, often not more than 10^5.
* `global_settings['changa_presets`]`: Presets used for running ChaNGa.  Make sure these are set (see (Installing diskpy)[https://github.com/ibackus/diskpy/wiki#3-setup-diskpy].