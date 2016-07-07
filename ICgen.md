ICgen is a package to generate initial conditions for NBody simulations of gaseous protoplanetary disks.  The general algorithm for creating initial conditions is:

 * Define a surface density profile for a gaseous disk
 * Define the temperature profile, star mass, gas properties...
 * Numerically solve hydrostatic equilibrium in the vertical direction to estimate the gas density.
 * Semi-randomly assign particle positions according to the density
 * Estimate circular velocites for the particles using [ChaNGa](https://github.com/N-BodyShop/changa) to calculate forces.
 * Generate a tipsy snapshot

## Surface Density Profiles
As with the [example below](#example), we will be working with an initial conditions object `IC`:
```python
IC = diskpy.ICgen.IC()
```
There are several different surface density profiles available.  The options controlling them are found in:
```python
IC.settings.sigma
```
A profile is selected by first setting `IC.settings.sigma.kind = 'profilekind'`
### Profile Settings
* **powerlaw**  sigma varies as `r^power` with a smooth interior and exterior cutoff applied
  * `Rd` Disk radius (SimArray, with units of length).  Defined as the radius where the outer-edge cutoff is applied.  Approximately the most unstable disk radius
  * `Qmin` Approximate minimum Toomre Q in the disk.  This is approximate because fully calculating Q requires having a completed disk model at hand, with density and velocity profiles calculated.
  * `n_points` Number of radial points to use in defining the surface density profile
  * `power` Powerlaw to use (e.g. -1)
  * `rin` Dimensionless (float) interior cutoff radius.  Defines at what fraction of `Rd` the internal cutoff will be applied.  Note that the maximum surface density will be interior to this.
  * `rmax` Maximum radius to estimate surface density at (as a dimensionless multiple of `Rd`)
  * `cutlength` Length of the exterior cutoff (in units of `Rd`)
* **mqws**  Surface density profile type used by [Mayer, Quinn, Wadsley & Stadel (2004)](http://adsabs.harvard.edu/abs/2004ApJ...609.1045M)
  * `rin` Interior of disk
  * `rout` Exterior of disk
  * `rmax` None should be okay (farther point to calculate sigma to)
  * `power` Unused (deprecated)
  * `m_disk` Disk mass (SimArray, units of mass)
  * `n_points` Number of radial points to use in defining the surface density profile
  * `Qmin` Approximate minimum Toomre Q in the disk.  This is approximate because fully calculating Q requires having a completed disk model at hand, with density and velocity profiles calculated.  `Qmin` is used to estimate the temperature.
* **viscous**  Approximates the surface density profile of a viscous disk: sigma ~ r^-gamma exp(-r^(2-gamma)), where r is a dimensionless radius and gamma is a constant less than 2.
  * `Rd` Disk radius (SimArray, units of mass)
  * `rin` Dimensionless (float) interior cutoff radius.  Defines at what fraction of `Rd` the internal cutoff will be applied.  Note that the maximum surface density will be interior to this.
  * `rmax` Maximum disk radius (in units of `Rd`) to calculate sigma to.
  * `power` Unused (deprecated)
  * `m_disk` Disk mass (SimArray, units of mass)
  * `n_points` Number of radial points to use in defining the surface density profile
  * `gamma` See definition of viscous profile above
* **gaussring**  Gaussian surface density (a thin ring), sigma ~ exp(-(R-Rd^2)/2a^2)
  * `Rd` Center of the gaussian profile (SimArray, units of length)
  * `ringwidth` Width of the ring (`a` in the definition above) (SimArray, units of length)
  * `m_disk` Disk mass (SimArray, units of mass)
  * `n_points` Number of radial points to calculate at

#### General profile settings
These are settings available to all profiles.  The are defined under `IC.settings.sigma`
* `innercut` If set, defines an inner radius to apply a step-function interior cutoff to any profile (should be a SimArray, units of length).  By default `innercut=None` and no interior cutoff is done.
* `outercut`  Same as `innercut`, but for applying an exterior step-function cutoff

## Example

from [diskpy/ICgen/example/IC_example.py](https://github.com/ibackus/diskpy/blob/master/ICgen/example/IC_example.py)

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
Echo the default settings to get an idea of what parameters can be changed
```python
IC.settings()
```
Set up the surface density profile settings.  Notice that right now the
Only setting under 'Sigma profile parameters' is kind: None
Lets use a simple powerlaw with cut-offs at the interior and edge of the
disk
```python
IC.settings.sigma.kind = 'powerlaw'
```
Other available kinds are 'MQWS' and 'viscous'
Now echo the sigma settings (defaults)
```python
IC.settings.sigma()
```
The important parameters to set are:
* **Rd** : Disk radius, should be a pynbody SimArray
* **Qmin** : Minimum estimated Toomre Q in the disk.  This will in general differ from the actual Q min.
* **n_points** : number of radial points to calculate sigma at

The other parameters include:
* **rin** : Dimensionless radius (multiple of disk radius) where the interior cut-off is applied.
* **rmax** : Maximum dimensionless radius (multiple of disk radius) to evaluate surface density at.
* **cutlength** : Dimensionless length scale of the exterior exponential cutoff (multiple of disk radius).

### Generate ICs

Lets generate a disk with powerlaw up to 10 AU followed by a cutoff
And a Q of 1.0
```python
IC.settings.sigma.Qmin = 1.0
IC.settings.sigma.n_points = 1000
IC.settings.sigma.Rd = SimArray(10.0, 'au')
IC.settings.sigma.power = -1
```
Lets be careful and save what we've done.  This will save the ICs to
IC.p in the current directory
```python
IC.save()
```
Lets look at the settings for calculating density/vertical hydroequilibrum
The defaults should be fine, but if higher resolution is wanted, try
dropping r_bin_tol by a factor of 10
Echo defaults:
```python
IC.settings.rho_calc()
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