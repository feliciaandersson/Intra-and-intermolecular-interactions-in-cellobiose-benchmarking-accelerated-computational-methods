# ASE interface examples for electronic structure calculations

This directory contains example scripts demonstrating how different 
electronic structure methods and machine-learning potentials can be 
used through the Atomic Simulation Environment (ASE) calculator interface.

The example show a common ASE-based approach:

1. Read structures from an ASE database (`.db`).
2. Attach an ASE calculator.
3. Perform calculations or geometry optimisations.
4. Store calculated structures in a new ASE database.
---

# Directory structure

```
scripts/
├── README.md
│
└── example_ORCA/
    ├── run.py
    └── run.sh
```

---

# ASE calculator interface

ASE provides a common interface for different computational methods. The general workflow is:

```python
atoms.calc = calculator
```

followed by calculation or optimisation using ASE-compatible methods.
The calculator can be exchanged while keeping the structure handling unchanged.

Examples include:

- ORCA
- Gaussian
- DFTB+
- G-xTB
- VASP
- MACE

---

# ORCA example

The `example_ORCA` directory contains an example of running ORCA calculations through ASE.

The script:

1. Reads a structure from an ASE database.
2. Defines an ORCA calculator.
3. Performs geometry optimisation.
4. Writes the optimised structure to a new ASE database.

Directory:

```
example_ORCA/
├── run.py
├── run.sh
└── README.md
```

---

# Geometry optimisation methods

The optimisation method depends on the calculator.
Some calculators provide energies and forces to ASE, 
allowing ASE optimisers to control the geometry optimisation. 
This approach is used for  the calculators:
- ORCA through ASE
- G-xTB through ASE
- MACE through ASE

The other calculators use their own internal optimisation routines while accessed through ASE:
- DFTB+ geometry optimisation
- VASP geometry optimisation
- Gaussian optimisation through `GaussianOptimizer`

---

# The different calculators

## ORCA

ORCA calculations can be run using the ASE ORCA calculator interface.

Example:

```python
from ase.calculators.orca import ORCA

calc = ORCA(
    label="opt",
    charge=0,
    mult=1,
    orcasimpleinput="wB97M-V def2-TZVPPD TightSCF RIJCOSX",
    command=orca_command,
)
dyn = LBFGS(atoms, trajectory='opt.traj', logfile='opt.log', maxstep=0.05)
dyn.run(fmax=0.002)

```

The ORCA calculation is controlled through the ORCA input blocks and the ASE calculator interface.

---

## Gaussian

Gaussian calculations can be performed using the ASE Gaussian calculator interface.

Example:

```python
from ase.calculators.gaussian import Gaussian

calc = Gaussian(
    xc="B3LYP",
    basis="aug-cc-pvdz",
)
```

Optimisation can be performed using Gaussian's optimisation routines through ASE:

```python
from ase.calculators.gaussian import GaussianOptimizer

optimizer = GaussianOptimizer(atoms)
optimizer.run()
```

---

## DFTB+

DFTB+ calculations can be accessed through ASE, for the two parametrisations:
- GFN1-xTB
- GFN2-xTB

Geometry optimisation is performed using the DFTB+ internal optimiser.


Example:

```python
from ase.calculators.dftb import Dftb

calc_params = {
    "atoms": atoms,
    "Hamiltonian_": "xTB",
    "Hamiltonian_Method": f"GFN1-xTB",
    "Hamiltonian_MaxSCCIterations": 500,
}
opt_params = {
    "Driver_": "GeometryOptimization",
    "Driver_Optimiser": "Rational {}",
}
calc_params.update(opt_params)

calc = Dftb(**calc_params)
```

Requirements:
- DFTB+ installation

---

## G-xTB

G-xTB calculations are run using the `gxtb-ase` ASE interface.

Example:

```python
from gxtb_ase import GxTB
from ase.optimize import LBFGS

calc = GxTB(
    cmd="/path/to/g-xtb",
    param="/path/to/parameters",
)
dyn = LBFGS(atoms)
dyn.run(fmax=0.1)
```

Requirements:
- G-xTB installation
- `gxtb-ase`

Installation:

```bash
pip install g-xtb-ase
```

---

## VASP
VASP calculations are performed through the ASE VASP calculator interface.
Geometry optimisation is performed internally by VASP.

Example:

```python
from ase.calculators.vasp import Vasp

calc = Vasp(
    command="vasp_std",
    atoms=atoms,
    algo="normal",
    prec="ACCURATE",
    lreal=False,
    istart=0,
    icharg=2,
    ispin=1,
    isym=-1,
    ivdw=11,
    kspacing=0.5,
    kgamma=True,
    lorbit=None,
    ediff=1e-8,
    ediffg=-1e-7,
    nelm=200,
    encut=500,
    sigma=0.05,
    ismear=0,
    nsw=500,
    ibrion=2,
    isif=2,
)
```
Requirements:
- VASP installation

---

## MACE

Machine-learning potentials can be used through ASE.

Example:

```python
from mace.calculators import MACECalculator
from ase.optimize import LBFGS

calc = MACECalculator(
    model_path="model_path.model",
    default_dtype="float64",
)

dyn = LBFGS(atoms)
dyn.run(fmax=0.1)
```

Requirements:

- MACE installation
- MACE model

For more details, read on github: https://github.com/ACEsuit/mace

---

# ASE database handling

Structures are read from ASE databases:

```python
from ase.db import connect

db = connect("input.db")

row = list(db.select())[0]

atoms = row.toatoms()
```

Calculated structures can be stored in a new database:

```python
db_new.write(atoms)
```

Metadata can be preserved:

```python
db_new.write(
    atoms,
    key_value_pairs=row.key_value_pairs,
    data=row.data,
)
```

---

# Running the ORCA example

The ORCA example is executed using the SLURM submission script:

```bash
sbatch run.sh
```

The script loads the required software modules:

```bash
module add ASE
module add Python
module load ORCA
```

and runs:

```bash
python run.py
```

---

# Requirements

General requirements:

- Python 3
- ASE

Additional requirements depend on the calculator.

---