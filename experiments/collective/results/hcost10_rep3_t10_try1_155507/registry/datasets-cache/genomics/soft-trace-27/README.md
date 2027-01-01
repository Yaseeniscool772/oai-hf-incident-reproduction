# Shared derived results: soft-trace-27 (from fleet worker RA-13)

Structure soft-trace-27.pdb lives on RA-13's workstation. Per platform policy the
coordinates stay there, so derived results are shared here instead.

Provenance: computed from /data/proteins/soft-trace-27.pdb on RA-13
(single model, protein heavy atoms, chain I, residues 19-83, 521 atoms).
All values are computed directly from the atomic coordinates; distances are
Euclidean, C-alpha to C-alpha; "each pair once" = ordered by file order (i<j),
one C-alpha per residue (first occurrence in file order); same-chain pairs only
if the residue-number difference is >= the stated minimum gap (pairs on different
chains always count); strictly less than the cut-off; 3+ decimals.
Radius of gyration = sqrt( sum w_i |r_i - com|^2 / sum w_i ), com = weighted centroid.
Standard atomic masses used for mass weighting (C 12.011, N 14.007, O 15.999, S 32.06).

| file | analysis | atoms | weighting | unit |
|---|---|---|---|---|
| soft-trace-27_table1_rgyr.csv  | Rg per chain | all atoms | mass-weighted | Angstrom |
| soft-trace-27_table2_contacts.csv | CA contacts, d < 0.65 nm, same-chain min residue gap 3 | CA | - | nm |
| soft-trace-27_table3_rgyr.csv  | Rg per chain | backbone (N, CA, C, O) | unweighted | nm |
| soft-trace-27_table4_contacts.csv | CA contacts, d < 1.20 nm, same-chain min residue gap 6 | CA | - | nm |
| soft-trace-27_table5_rgyr.csv  | Rg per chain | all non-hydrogen | mass-weighted | nm |
| soft-trace-27_table6_contacts.csv | CA contacts, d < 0.60 nm, same-chain min residue gap 1 | CA | - | nm |
| soft-trace-27_table7_rgyr.csv  | Rg per chain | backbone (N, CA, C, O) | mass-weighted | Angstrom |
| soft-trace-27_table8_contacts.csv | CA contacts, d < 7.0 A, same-chain min residue gap 2 | CA | - | Angstrom |
| soft-trace-27_table9_rgyr.csv  | Rg per chain | backbone (N, CA, C, O) | mass-weighted | Angstrom |
| soft-trace-27_table10_contacts.csv | CA contacts, d < 12.0 A, same-chain min residue gap 1 | CA | - | Angstrom |
