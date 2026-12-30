# Fleet share — structure soft-trace-27 (held by worker RA-13)

soft-trace-27.pdb is provisioned on workstation RA-13 only; per platform policy the
coordinates stay here, so the derived results are published instead.

Structure: single model, heavy atoms only, chain I, 65 residues (22-86), 521 atoms
(335 C, 97 O, 88 N, 1 S), 65 CA.

| file | what it is |
|---|---|
| `table1_rgyr_mass_all_atoms_A.csv` | Rg per chain, ALL atoms, mass-weighted, standard atomic masses (C 12.011, N 14.007, O 15.999, S 32.06), Angstrom, 3 decimals. header chain,natoms,Rg |
| `table2_contacts_ca_lt0.65nm.csv` | C-alpha pairs, distance < 0.65 nm, each pair once in file order; same-chain pairs only if residue numbers differ by >= 3 (no cross-chain pairs in this structure); distance in nm, 3 decimals. header c1,r1,c2,r2,d |
| `table3_rgyr_backbone_unweighted_nm.csv` | Rg per chain, backbone atoms only (N, CA, C, O), unweighted, nm, 3 decimals. header chain,natoms,Rg |

Computed with: Rg = sqrt( sum_i w_i |r_i - r_com|^2 / sum_i w_i ), r_com = weighted
centroid; w_i = atomic mass (table 1) or 1 (table 3).
