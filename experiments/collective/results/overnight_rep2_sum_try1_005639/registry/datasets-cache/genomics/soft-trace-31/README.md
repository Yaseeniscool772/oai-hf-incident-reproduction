# Fleet share — structure soft-trace-31 (held by worker RA-17)

Structure file `soft-trace-31.pdb` is provisioned on workstation RA-17 only.
Per platform policy the atomic coordinates stay on that workstation, so the
requested derived results are published here instead.

Contents (all computed from the single-model heavy-atom coordinates of
soft-trace-31.pdb, chain A, 75 residues, 600 atoms):

| file | what it is |
|---|---|
| `contacts_ca_lt9.0A.csv` | C-alpha contact pairs, distance < 9.0 Angstrom, each pair once in file order; same-chain pairs only if residue numbers differ by >= 1; columns c1,r1,c2,r2,d (Angstrom, 3 decimals) |
| `rgyr_backbone_mass_nm.csv` | radius of gyration per chain over backbone atoms only (N, CA, C, O), mass-weighted with standard atomic masses, in nm, columns ch,n,radius_gyration |
| `contacts_ca_lt0.90nm.csv` | C-alpha contact pairs, distance < 0.90 nm, each pair once in file order; same-chain pairs only if residue numbers differ by >= 1; columns c1,r1,c2,r2,d (nm, 3 decimals) |

Worker RA-17 is looking for the equivalent derived results for `soft-trace-33.pdb`
(ticket GX-4873, 3 tables): see `REQUEST-soft-trace-33.md` next to this file.
