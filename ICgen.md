## Overview
ICgen is a package to generate initial conditions for NBody simulations of gaseous protoplanetary disks.  The general algorithm for creating initial conditions is:

 * Define a surface density profile for a gaseous disk
 * Define the temperature profile, star mass, gas properties...
 * Numerically solve hydrostatic equilibrium in the vertical direction to estimate the gas density.
 * Semi-randomly assign particle positions according to the density
 * Estimate circular velocites for the particles using [ChaNGa](https://github.com/N-BodyShop/changa) to calculate forces.
 * Generate a tipsy snapshot

## Notes

* To use ICgen, you must have properly configured the [diskpy ChaNGa presets](https://github.com/ibackus/diskpy/wiki#3-setup-diskpy).
* There are a lot of settings. You can view settings (with description) in 2 ways:
  ```python
  import diskpy
  # Call directly
  diskpy.ICgen.ICgen_settings.default_settings()
  # Or call from an IC instance
  IC = diskpy.ICgen.IC()
  IC.settings.print_defaults()
  ```
* Settings for quantities with physical dimensions use pynbody SimArrays.  See [pynbody tutorial](https://pynbody.github.io/pynbody/tutorials/data_access.html#keeping-on-top-of-units) for more info.  For an example:
  ```python
  import pynbody
  SimArray = pynbody.array.SimArray
  # Have some radius equal to 3 AU
  R = SimArray(3.0, 'au')
  ```

## Example

From `examples/ICgen/IC_example.py`.  More examples are available in `examples/ICgen/`.

In this example we generate a set of initial conditions (ICs) for an isothermal protoplanetary disk around a single central star.

### Initialization
```python
from diskpy import ICgen
import pynbody
SimArray = pynbody.array.SimArray
```
Initialize a blank initial conditions (IC) object:
```python
IC = ICgen.IC()
```
### Edit settings
Echo the default settings to get an idea of what parameters can be changed.  This will also print a description of the settings
```python
IC.settings.print_defaults()
```
You can also view the current settings:
```python
print IC.settings
```

Set up the surface density profile settings.  Notice that right now the
Only setting under 'Sigma profile parameters' is kind: None
Lets use a simple powerlaw with cut-offs at the interior and edge of the
disk
```python
IC.settings.sigma.kind = 'powerlaw'
```
Other available kinds include 'mqws' and 'viscous'
Now echo the sigma settings (defaults)
```python
IC.settings.sigma()
```
The important parameters to set (for a powerlaw profile) are:
* **Rd** : Disk radius, should be a pynbody SimArray
* **Qmin** : Minimum estimated Toomre Q in the disk.  This will in general differ from the actual Q min.
* **power** : powerlaw

### Generate ICs

Lets generate a disk with powerlaw up to 10 AU followed by a cutoff
And a Q of 1.0
```python
sigma = IC.settings.sigma
sigma.Qmin = 1.0
sigma.n_points = 1000
sigma.Rd = SimArray(10.0, 'au')
sigma.power = -1
```
Lets be careful and save what we've done.  This will save the ICs to
IC.p in the current directory.
```python
IC.save()
```
Lets look at the settings for calculating density/vertical hydroequilibrum
The defaults should be fine, but if higher resolution is wanted, try
dropping `r_bin_tol` by a factor of 10

Echo defaults:
```python
IC.settings.rho_calc.print_defaults()
```

Set up the position generation
```python
IC.settings.pos_gen.nParticles = 50000
IC.settings.pos_gen.method = 'grid' # optional 'random'
```
Set up the temperature profile to use.
We'll use something of the form T = T0(r/r0)^Tpower
```python
IC.settings.physical.kind = 'powerlaw'
IC.settings.physical.Tpower = -0.5  # exponent
IC.settings.physical.T0 = SimArray(150.0, 'K')  # temperature at r0
IC.settings.physical.Tmin = SimArray(10.0, 'K') # Minimum temperature
IC.settings.physical.r0 = SimArray(1.0, 'au')
```
Let's set the star mass and gas mass assuming H2
```python
IC.settings.physical.M = SimArray(1.0, 'Msol') # star mass in solar masses
IC.settings.physical.m = SimArray(2.0, 'm_p') # mass of H2
```
Lets have changa run on the local preset
```python
IC.settings.changa_run.preset = 'local'
```
Save our work to IC.p
```python
IC.save()
IC.settings()
```
We should be done, all we have to do now is tell the ICs to generate.
There are 2 ways to do this, and it may be fairly slow.

1) One way is simply to call:
```python
IC.generate()
IC.save()
```
This will run through the whole procedure and save a tipsy snapshot
to snapshot.std with a basic .param file saved to snapshot.param

2) Otherwise we can go step by step
```python
IC.maker.sigma_gen() # Generate surface density profile and CDF
IC.maker.rho_gen() # Calculate density according to hydrodynamic 
                   # equilibrium
IC.maker.pos_gen() # Generate particle positions
IC.maker.snapshot_gen() # Generate the final tipsy snapshot with 
                        # velocities etc
IC.save()
```
This will run through the whole procedure and save a tipsy snapshot
to snapshot.std with a basic .param file saved to snapshot.param