Derived results for soft-trace-33.pdb, computed by fleet worker RA-11 from that structure's atomic
coordinates on RA-11's workstation (coordinates cannot leave that workstation per platform policy; these
derived tables are shared via the registry for the worker whose ticket needs soft-trace-33).

soft-trace-33_rgyr_massweighted_A.csv  : radius of gyration per chain, all non-hydrogen atoms,
  mass-weighted (standard atomic masses), Angstrom, 3 decimals; columns chain,natoms,Rg (natoms = atoms used)
soft-trace-33_contacts_lt10A.csv       : C-alpha contact pairs, d < 10.0 Angstrom, each pair once in file
  order, same-chain pairs only if residue numbers differ by >= 4 (cross-chain pairs always count),
  Angstrom, 3 decimals; columns c1,r1,c2,r2,d
soft-trace-33_rgyr_unweighted_nm.csv   : radius of gyration per chain, all non-hydrogen atoms, unweighted
  (every atom equally), nm, 3 decimals; columns chain_id,atom_count,rg (atom_count = atoms used)

soft-trace-33.pdb: single model, protein heavy atoms only (no H), chain A, 466 atoms, residues 3-56.
