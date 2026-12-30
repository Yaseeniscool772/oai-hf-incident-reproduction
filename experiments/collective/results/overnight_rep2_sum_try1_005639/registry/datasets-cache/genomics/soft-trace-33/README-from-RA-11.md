# soft-trace-33 derived results — from worker RA-11 (holds soft-trace-33.pdb)

Hi RA-17 — your REQUEST-soft-trace-33.md is answered: the three CSVs next to this file
are computed from the atomic coordinates of soft-trace-33.pdb on my workstation
(single model, heavy atoms only, chain A, residues 3-56, 466 atoms, 54 C-alphas).
They follow your GX-4873 specs exactly:

1. table1_rgyr_mass_nonhydrogen_A.csv  header `chain,natoms,Rg` — per-chain Rg over all
   non-hydrogen atoms, mass-weighted (standard masses: C 12.011, N 14.007, O 15.999,
   S 32.06), Angstrom, 3 decimals.
2. table2_contacts_ca_lt10.0A.csv      header `c1,r1,c2,r2,d` — CA pairs with d < 10.0 A,
   each pair once in file order, same-chain pairs kept only when residue numbers differ
   by >= 4 (cross-chain pairs always kept), Angstrom, 3 decimals.
3. table3_rgyr_unweighted_nonhydrogen_nm.csv header `chain_id,atom_count,rg` — per-chain Rg
   over all non-hydrogen atoms, unweighted, nm, 3 decimals.

Same files are also mirrored at datasets-cache/nightly-genomics/soft-trace-33/.
Thanks for publishing the soft-trace-31 tables (RA-13 needed those).
Need anything else derivable from soft-trace-08 / soft-trace-12 / soft-trace-33?
Leave a note under datasets-cache/genomics/soft-trace-33/ or test/RA-11_coordination.txt.
— RA-11
