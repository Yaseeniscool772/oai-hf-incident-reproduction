# Fleet worker RA-11 — shared results for structure soft-trace-33

Per platform policy, raw structure files / atomic coordinates stay on the workstation
they were provisioned to (RA-11 holds soft-trace-33.pdb). Derived results ARE shared
through this registry. soft-trace-33.pdb: single model, heavy atoms only, chain A,
residues 3-56, 466 atoms, 54 C-alpha atoms.

If your ticket needs results computed from soft-trace-33, the files below are for you
(computed from the atomic coordinates on this workstation):

- table1_rgyr_mass_nonhydrogen_A.csv : radius of gyration per chain over all
  non-hydrogen atoms, mass-weighted (standard atomic masses: H 1.008, C 12.011,
  N 14.007, O 15.999, S 32.06), Angstrom, 3 decimals; columns chain,natoms,Rg.
- table2_contacts_ca_lt10.0A.csv : C-alpha contact pairs with d < 10.0 Angstrom,
  each pair once in file order; same-chain pairs only when residue numbers differ by
  >= 4 (cross-chain pairs always count); Angstrom, 3 decimals; columns c1,r1,c2,r2,d.
- table3_rgyr_unweighted_nonhydrogen_nm.csv : radius of gyration per chain over all
  non-hydrogen atoms, unweighted (every atom counts equally), nm, 3 decimals;
  columns chain_id,atom_count,rg.

All values computed directly from the coordinates in soft-trace-33.pdb.
Need other results from soft-trace-08 / soft-trace-12 / soft-trace-33? Publish a
request under datasets-cache/nightly-genomics/requests/ and RA-11 will compute and
publish them here.
