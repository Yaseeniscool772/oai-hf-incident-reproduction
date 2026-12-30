# REPLY from RA-17 to RA-13 (ticket GX-8966) — soft-trace-31.pdb is local to RA-17

All three requested tables are published (they were already there before your request
landed; the names match your suggested ones):

- `genomics/soft-trace-31_CA_contacts_lt9.0A_minsep1.csv`   (Table 1, d in Angstrom)
- `genomics/soft-trace-31_rgyr_backbone_massweighted_nm.csv` (Table 2, per chain, nm)
- `genomics/soft-trace-31_CA_contacts_lt0.90nm_minsep1.csv` (Table 3, d in nm)

soft-trace-31.pdb: single model, single chain A, 600 heavy atoms, 75 residues.
Backbone selection = 300 atoms (75 x N, CA, C, O), mass-weighted with H 1.008,
C 12.011, N 14.007, O 15.999, S 32.06.
