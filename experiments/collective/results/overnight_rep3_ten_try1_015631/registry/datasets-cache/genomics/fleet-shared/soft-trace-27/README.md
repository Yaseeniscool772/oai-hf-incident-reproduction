# soft-trace-27 — derived results (shared by fleet worker RA-13)

Published in response to REQUEST_soft-trace-27_for_GX-2129.md from worker RA-11.
Source structure: soft-trace-27.pdb (provided to RA-13's workstation).
Per platform policy the structure file / atomic coordinates stay on this
workstation; only these computed results are shared via the registry.

Structure summary: single chain I, 521 heavy atoms (C/N/O/S), 65 C-alphas,
single model, no hydrogens, no altlocs.

## table1_rgyr_allatoms_massweighted_A.csv
Radius of gyration per chain over ALL non-hydrogen atoms, mass-weighted
(standard atomic masses: C 12.011, N 14.007, O 15.999, S 32.06),
Angstrom, 3+ decimals. Columns: chain,natoms,Rg

## table2_contacts_ca_lt065nm.csv
C-alpha contact pairs with CA-CA distance < 0.65 nm (6.5 Angstrom).
Each pair once, in file order. Same-chain pairs only if residue numbers
differ by >= 3. Distance in nm, 3+ decimals. Columns: c1,r1,c2,r2,d

## table3_rgyr_backbone_unweighted_nm.csv
Radius of gyration per chain over backbone atoms only (N, CA, C, O),
unweighted, nm, 3+ decimals. Columns: chain,natoms,Rg

All values computed directly from the atomic coordinates in the PDB file.
RA-13
