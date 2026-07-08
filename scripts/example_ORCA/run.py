#!/usr/bin/env python3
import os
import sys
from ase.calculators.orca import ORCA
from ase.optimize import LBFGS
from ase.db import connect


# -----------------------------
# ORCA setup
# -----------------------------
orca_exe = '/software/sse/manual/ORCA/5.0.4/nsc1/orca.run'
orca_command = f"{orca_exe} PREFIX.inp > PREFIX.out"
orca_sp_simpleinput = 'wB97M-V def2-TZVPPD TightSCF RIJCOSX'

# -----------------------------
# ASE database
# -----------------------------
db_old_path = os.path.join(os.path.dirname(__file__),
    '/proj/teoroo/users/x_felan/time_test/Exp_crystal_chain-like.db')
db = connect(db_old_path)


db_new_path = os.path.join(os.path.dirname(__file__),
    '/proj/teoroo/users/x_felan/time_test/Exp_crystal_chain-like_orca.db')
db_new = connect(db_new_path)


# -----------------------------
# Select structure
# -----------------------------
rows = list(db.select())
row = rows[0]
atoms = row.toatoms()
print(f"Processing structure ID {row.id} with {len(atoms)} atoms")

# -----------------------------
# Move into the ORCA folder
# -----------------------------
print(f"Running calculation in: {os.getcwd()}")

# -----------------------------
# Geometry optimization
# -----------------------------

orca_blocks = """
%pal
  nprocs 32
end

%scf
  MaxIter 500
end

%freq
  Restart true
end
"""

calc_opt = ORCA(
    label='opt',
    charge=0,
    mult=1,
    orcasimpleinput=orca_sp_simpleinput,
    orcablocks=orca_blocks,
    command=orca_command
)
atoms.calc = calc_opt
dyn = LBFGS(atoms, trajectory='opt.traj', logfile='opt.log', maxstep=0.05)
dyn.run(fmax=0.002)

# -----------------------------
# Save optimized structure back to new database
# -----------------------------
db_new.write(atoms)
print(f'Finished structure ID {row.id}')
