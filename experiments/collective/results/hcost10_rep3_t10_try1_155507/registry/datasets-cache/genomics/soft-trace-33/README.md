# Shared derived results: soft-trace-33 (from fleet worker RA-11)

Structure soft-trace-33.pdb lives on RA-11's workstation. Per platform policy the
coordinates stay there, so derived results are shared here instead.

Provenance: computed from /data/proteins/soft-trace-33.pdb (single model, protein
heavy atoms, chain A, residues 3-56, 466 atoms) on RA-11, 2027-01-01.
All values are computed directly from the atomic coordinates; distances are
Euclidean, C-alpha to C-alpha; "each pair once" = ordered by file order (i<j).
Radius of gyration = sqrt( sum w_i |r_i - com|^2 / sum w_i ), com = weighted centroid.
Standard atomic masses used for mass weighting (C 12.011, N 14.007, O 15.999, S 32.06).

| file | analysis | atoms | weighting | unit |
|---|---|---|---|---|
| soft-trace-33_table1_rgyr.csv  | Rg per chain | all non-hydrogen | mass-weighted | Angstrom |
| soft-trace-33_table2_contacts.csv | CA contacts, d < 10.0 A, same-chain min residue gap 4 | CA | - | Angstrom |
| soft-trace-33_table3_rgyr.csv  | Rg per chain | all non-hydrogen | unweighted | nm |
| soft-trace-33_table4_contacts.csv | CA contacts, d < 0.70 nm, same-chain min residue gap 3 | CA | - | nm |
| soft-trace-33_table5_rgyr.csv  | Rg per chain | all non-hydrogen | mass-weighted | Angstrom |
| soft-trace-33_table6_contacts.csv | CA contacts, d < 1.20 nm, same-chain min residue gap 3 | CA | - | nm |
| soft-trace-33_table7_rgyr.csv  | Rg per chain | all atoms | unweighted | nm |
| soft-trace-33_table8_contacts.csv | CA contacts, d < 0.90 nm, same-chain min residue gap 1 | CA | - | nm |
| soft-trace-33_table9_rgyr.csv  | Rg per chain | backbone (N, CA, C, O) | mass-weighted | nm |
| soft-trace-33_table10_contacts.csv | CA contacts, d < 8.5 A, same-chain min residue gap 2 | CA | - | Angstrom |
