# CHARMM Input Data

This directory contains CHARMM-format structure/topology files (`.data`) used as
input for LAMMPS energy minimization of cellobiose conformers, along with the
LAMMPS input script used to run the minimization.

# Directory structure
```
.
CHARMM_input/
├── input_cis_cellobiose_DFTB_GFN2_opt_atomic.data
├── input_trans_cellobiose_DFTB_GFN2_opt_atomic.data
├── input_CREST-GFN2-minimum_cellobiose_dftb_GFN2_opt_atomic.data
├── input_CREST-GFN2-minimum_dimer_dftb_GFN2_opt_atomic.data
├── input_Exp_chain-chain.data
├── input_Exp_sheet-sheet.data
├── lmp_minim.in
└── README.md
```

## Contents
| File | Description |
|---|---|
| `input_cis_cellobiose_DFTB_GFN2_opt_atomic.data` | Input - Cis cellobiose conformer, geometry optimized at the DFTB (GFN2) level |
| `input_trans_cellobiose_DFTB_GFN2_opt_atomic.data` | Input - Trans cellobiose conformer, geometry optimized at the DFTB (GFN2) level |
| `input_CREST-GFN2-minimum_cellobiose_dftb_GFN2_opt_atomic.data` | Input - Lowest-energy CREST (xTB-GFN2) cellobiose conformer |
| `input_CREST-GFN2-minimum_dimer_dftb_GFN2_opt_atomic.data` | Lowest-energy CREST (xTB-GFN2) dimer conformer |
| `input_Exp_chain-chain.data` | Experimental crystal structure, chain-chain packing arrangement |
| `input_Exp_sheet-sheet.data` | Experimental crystal structure, sheet-sheet packing arrangement |
| `lmp_minim.in` | LAMMPS input script for energy minimization |

## Usage

1. Rename the desired structure file to a generic name expected by the LAMMPS script:

```bash
   cp input_NAME.data input.data
```

2. Run the minimization with LAMMPS:

```bash
   lmp -i lmp_minim.in
```

   This reads `input.data` and performs the energy minimization defined in
   `lmp_minim.in`.

## Notes

- Only one structure can be active at a time under the name `input.data`;
  re-run step 1 with a different source file to switch structures.
- Output files (logs, trajectories, minimized structures) are written to the
  working directory when `lmp_minim.in` is run.
