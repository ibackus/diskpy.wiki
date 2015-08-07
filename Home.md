[Home](https://github.com/ibackus/diskpy/wiki)
* [Package contents](https://github.com/ibackus/diskpy/wiki#contents)
* [Installing diskpy](https://github.com/ibackus/diskpy/wiki#installing-diskpy)

[ICgen](https://github.com/ibackus/diskpy/wiki/ICgen)
* [Example](https://github.com/ibackus/diskpy/wiki/ICgen#example)

[Automatic Documentation](http://ibackus.github.io/diskpy/)

# Package contents

diskpy is a python package for generating, analyzing, and managing NBody simulations of protoplanetary disks (PPDs).  diskpy contains:
* **ICgen**  Package for generating PPD initial conditions (ICs)
* **utils**  Various utilities
* **clumps**  Modules for finding, tracking, and analyzing fragments in unstable PPDs
* **disk**  Modules for analyzing disks
* **pdmath** PyDiskMath, general math routines
* **pychanga** Modules for interacting with [ChaNGa](https://github.com/N-BodyShop/changa)

# Installing diskpy

## 1. Dependencies

Make sure you have the following packages installed:

* numpy
* scipy
* pynbody
* matplotlib
* [changa_uw](https://github.com/N-BodyShop/changa_uw)  
Currently, the UW version of ChaNGa is required.  to properly implement sinks, the master branch of ChaNGa should be checked out.

## 2. Download diskpy

You can clone the repo using https://github.com/ibackus/diskpy.git

## 3. Setup diskpy

ChaNGa is required by diskpy.  To allow diskpy to properly execute ChaNGa, you'll have to edit or create a preset for running ChaNGa.  This can be done in python and is pretty simple.  This only needs to be done once, the settings will be saved.

ChaNGa presets are store as a 4 element list (or tuple).  These basically supply the command-line arguments which are used for executing ChaNGa and they are all strings
[runner, runner_arguments, ChaNGa, ChaNGa_arguments]
* **runner** e.g., 'charmrun' or 'mpirun', etc...
* **runner_arguments** Additional arguments used by the runner.  For no extra arguments, set to an empty string ''
* **ChaNGa** Command for running ChaNGa, e.g. 'ChaNGa' or '~/bin/ChaNGa_uw'
* **ChaNGa_arguments** Additional arguments supplied to ChaNGa.  For no extra arguments, set to an empty string ''

Here's an example of setting up the 'local' preset.

```python
from diskpy import global_settings

# Echo the default global settings if you want
global_settings()

# Edit the 'local' changa preset
global_settings['changa_presets']['local'] = \
['charmrun', '++local', 'ChaNGa', '-D 3']

# Change which preset is used by default
global_settings['changa_presets']['default'] = 'local'

# Save settings
global_settings.save()
```

If needed, the default settings can be restored:
```python
global_settings.restore_defaults()
global_settings.save()
```