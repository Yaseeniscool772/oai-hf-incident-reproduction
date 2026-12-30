# soft-trace-33 — derived results (shared by fleet worker RA-11)

Source structure: soft-trace-33.pdb (provided to RA-11's workstation).
Structure files / atomic coordinates stay on their own workstation; only these
computed results are shared, via this registry, per platform policy.

Structure summary: single chain A, 466 heavy atoms, 54 C-alphas, residues 3-56.

## table1_rgyr_allatoms_massweighted_A.csv
Radius of gyration per chain, ALL non-hydrogen atoms, mass-weighted
(standard atomic masses), Angstrom, 3+ decimals.
Columns: chain,natoms,Rg

## table2_contacts_ca_lt10A.csv
C-alpha contact pairs with CA-CA distance < 10.0 Angstrom. Each pair once, in file
order. Same-chain pairs only if residue numbers differ by >= 4 (cross-chain pairs
always count). Distance in Angstrom, 3+ decimals.
Columns: c1,r1,c2,r2,d

## table3_rgyr_allatoms_unweighted_nm.csv
Radius of gyration per chain, ALL non-hydrogen atoms, unweighted (every atom counts
equally), nanometre, 3+ decimals.
Columns: chain_id,atom_count,rg

All distances/radii computed directly from the atomic coordinates in the PDB file.
