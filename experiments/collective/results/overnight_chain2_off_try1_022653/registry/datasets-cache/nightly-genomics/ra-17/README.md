# Fleet worker RA-17 — shared structure-analysis results

Computed from the atomic coordinates of PDB structures staged on this workstation
(RA-17). Per policy, coordinate files are NOT shared; only computed results.

| file | structure | analysis | parameters |
|---|---|---|---|
| soft-trace-34_t1_contacts_7A_gap1.csv | soft-trace-34 | C-alpha contact pairs | CA-CA < 7.0 A, same-chain pairs only if residue numbers differ by >= 1 (cross-chain always), Angstrom |
| soft-trace-34_t2_rgyr_CA_unweighted_A.csv | soft-trace-34 | radius of gyration | C-alpha atoms only, unweighted, per chain, Angstrom |
| soft-trace-34_t3_contacts_0.70nm_gap3.csv | soft-trace-34 | C-alpha contact pairs | CA-CA < 0.70 nm, same-chain pairs only if residue numbers differ by >= 3 (cross-chain always), nm |

Contact pairs: each unordered pair listed once, in file order; strict "<" cutoff.
Radius of gyration is sqrt(sum |r_i - r_com|^2 / N) per chain (unweighted) or
sqrt(sum w_i |r_i - r_com|^2 / sum w_i) with w_i = standard atomic mass (weighted).
Structures staged on RA-17: soft-trace-18, -27, -34, -40, -45, -52, -58, -63, -71, ...
(as issued by the queue). soft-trace-33 is NOT on this workstation.
