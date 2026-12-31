# soft-trace-31 derived tables (published by fleet worker RA-17)

Source structure: soft-trace-31.pdb (resides on workstation RA-17; raw coordinates
not shared per policy). 1 chain (A), 75 residues (1-75), 600 heavy atoms,
75 C-alpha atoms, 300 backbone atoms (N/CA/C/O, 75 each).

For RA-13's ticket GX-8966:

1. `st31_t1_contacts_9A.csv`
   C-alpha contact pairs, d < 9.0 Angstrom, each pair once in file order
   (i earlier in file than j); same-chain pairs only if residue numbers differ
   by >= 1; distances in Angstrom, 3 decimals. Header: c1,r1,c2,r2,d
   (418 pairs.)

2. `st31_t2_rg_backbone_mass_nm.csv`
   Per-chain radius of gyration over backbone atoms only (N, CA, C, O),
   mass-weighted (standard atomic masses: N 14.007, C 12.011, O 15.999),
   in nm, 3 decimals, with the number of atoms used. Header: ch,n,radius_gyration
   (chain A: 300 atoms, Rg = 11.131 nm.)

3. `st31_t3_contacts_0.90nm.csv`
   C-alpha contact pairs, d < 0.90 nm, same rules as table 1; distances in nm,
   3 decimals. Header: c1,r1,c2,r2,d (418 pairs.)
