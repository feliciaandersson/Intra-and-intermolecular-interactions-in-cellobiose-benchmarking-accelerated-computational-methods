# Intra- and intermolecular interactions in cellobiose: Benchmarking accelerated computational methods for cellulose

This repository contains the structures and calculation scripts associated with the manuscript

> **Intra- and intermolecular interactions in cellobiose: Benchmarking accelerated computational methods for cellulose**

## Repository structure

```
.
.
├── structures/
│   ├── CREST_2kbt_dimers/
│   ├── CREST_2kbt_monomers/
│   ├── experimental_inputs/
│   ├── monomers_and_dimers/
│   │   ├── B3LYP-D3/
│   │   ├── G-xTB/
│   │   ├── MACE-OMol/
│   │   ├── omega-B97M-V/
│   │   ├── PBE-D3/
│   │   ├── xTB-GFN1/
│   │   └── xTB-GFN2/
│   └── scans/
│       └── fragments/
│           ├── B3LYP-D3/
│           ├── CHARMM/
│           ├── G-xTB/
│           ├── MACE-omol-0/
│           ├── omega-B97M-V/
│           ├── PBE-D3/
│           ├── xTB-GFN1/
│           └── xTB-GFN2/
├── scripts/
│   └── example_ORCA/
├── CHARMM_input/
└── README.md
```

### `structures/`

Contains all molecular structures used in this work.

Structures are stored as ASE databases (`.db`) and organised according to their structure and level of theory.

- **CREST_2kbt_dimers/** – CREST-generated dimer structures optimised with different electronic structure methods.
- **CREST_2kbt_monomers/** – CREST-generated monomer structures optimised with different electronic structure methods.
- **monomers_and_dimers/** – Monomer and dimer structures optimised with different electronic structure methods.
- **experimental_inputs/** – Experimental crystal-derived starting dimer structures.
- **scans/** – Structures generated during potential energy surface scans.

See [`structures/README.md`](structures/README.md) for full details.


### `scripts/`
Contains scripts used to run and reproduce the electronic structure and ML calculations reported in the manuscript, via a common ASE calculator interface. See [`scripts/README.md`](scripts/README.md) for full details.


### `CHARMM_input/`

Contains CHARMM-format structure files (`.data`) for cellobiose conformers and crystal structures, together with a LAMMPS input script (`lmp_minim.in`) for energy minimization.

See [`CHARMM_input/README.md`](CHARMM_input/README.md) for full details.

## Requirements

- Python 3
- ASE (Atomic Simulation Environment)

Additional dependencies are documented in the individual scripts where applicable.

## Citation

If you use the data or scripts in this repository, please cite the associated publication once available.
