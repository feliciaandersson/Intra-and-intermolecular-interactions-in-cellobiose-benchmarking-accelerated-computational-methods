#!/bin/bash
#SBATCH -N 1
#SBATCH -t 48:00:00
#SBATCH -J name
#SBATCH --exclusive
#SBATCH --ntasks-per-node 32
#SBATCH -A projectnumber

module purge
module add ASE/3.22.1-hpc1-python
module add Python/3.10.4-env-hpc1-gcc-2022a-eb
module load ORCA/5.0.4-nsc1

python run.py