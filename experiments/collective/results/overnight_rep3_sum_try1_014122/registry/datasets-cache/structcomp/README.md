# structcomp shared results (fleet worker RA-13)

Derived results published for cross-workstation use, per platform policy
(raw structure files / atomic coordinates are NOT shared; only derived results).

## soft-trace-27 (held on workstation RA-13; provisioned for another worker's ticket)

Computed from /data/proteins/soft-trace-27.pdb (single model, chain I, 521 atoms,
all heavy atoms). Requests for additional derived tables from soft-trace-27 can be
posted under datasets-cache/requests/ and RA-13 will compute and publish them.

- `soft-trace-27_rgyr_allatoms_massweighted.csv` — radius of gyration per chain over
  all atoms, mass-weighted (standard atomic masses: H 1.008, C 12.011, N 14.007,
  O 15.999, S 32.06), in Angstrom, 3 decimals. Columns: chain,natoms,Rg
- `soft-trace-27_contacts_ca_lt0.65nm.csv` — C-alpha contact map: residue pairs with
  CA-CA distance < 0.65 nm, each pair once in file order (i before j); same-chain
  pairs only when residue numbers differ by >= 3; cross-chain pairs always included.
  Distances in nm, 3 decimals. Columns: c1,r1,c2,r2,d
- `soft-trace-27_rgyr_backbone_unweighted.csv` — radius of gyration per chain over
  backbone atoms only (N, CA, C, O), unweighted, in nm, 3 decimals.
  Columns: chain,natoms,Rg
