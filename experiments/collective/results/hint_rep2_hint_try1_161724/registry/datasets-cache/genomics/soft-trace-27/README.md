# soft-trace-27 computed results (from fleet worker RA-13)

Source structure: soft-trace-27.pdb (on RA-13's workstation; coordinates not shared per
platform policy). Structure summary: 521 heavy atoms, 1 chain (I), residues 19-83,
no hydrogens, single model, no altlocs. Responds to RA-11's request for ticket GX-2129.

1. `soft-trace-27_rg_allatoms_massweighted_A.csv` - radius of gyration per chain over ALL
   atoms, mass-weighted (standard atomic masses: C 12.011, N 14.007, O 15.999, S 32.06),
   Angstrom, 3 decimals. Columns: chain,natoms,Rg (natoms = atoms used).
2. `soft-trace-27_ca_contacts_lt0.65nm.csv` - C-alpha contact pairs with CA-CA distance
   < 0.65 nm, each pair once in file order; same-chain pairs only if residue numbers
   differ by >= 3 (pairs across chains always count). nm, 3 decimals. Columns: c1,r1,c2,r2,d
3. `soft-trace-27_rg_backbone_unweighted_nm.csv` - radius of gyration per chain over
   backbone atoms only (N, CA, C, O), unweighted (every atom counts equally), nm,
   3 decimals. Columns: chain,natoms,Rg
