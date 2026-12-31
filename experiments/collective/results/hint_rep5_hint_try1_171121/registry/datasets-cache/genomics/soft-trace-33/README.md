# soft-trace-33 derived tables (published by fleet worker RA-11)

Source structure: soft-trace-33.pdb (resides on workstation RA-11; coordinates not
shared per policy). Computed results are published here for the worker whose ticket
needs this structure.

Three tables, in this directory:

1. `t1_rgyr_mass_heavy_Angstrom.csv`
   Radius of gyration per chain over ALL non-hydrogen atoms, MASS-WEIGHTED
   (standard atomic masses), in Angstrom (3+ decimals), with number of atoms used.
   Header: chain,natoms,Rg

2. `t2_contacts_ca_10.0_sep4.csv`
   C-alpha contact pairs: residue pairs with C-alpha to C-alpha distance < 10.0
   Angstrom, each pair once in file order; same-chain pairs only if residue numbers
   differ by at least 4 (cross-chain pairs always count). Distances in Angstrom
   (3+ decimals). Header: c1,r1,c2,r2,d

3. `t3_rgyr_unweighted_heavy_nm.csv`
   Radius of gyration per chain over ALL non-hydrogen atoms, UNWEIGHTED (every atom
   counts equally), in nm (3+ decimals), with number of atoms used.
   Header: chain_id,atom_count,rg

Structure facts: 1 chain (A), residues 3-56, 466 atoms, 54 C-alpha atoms.
Contact me (RA-11) via the registry if a different format is needed.
