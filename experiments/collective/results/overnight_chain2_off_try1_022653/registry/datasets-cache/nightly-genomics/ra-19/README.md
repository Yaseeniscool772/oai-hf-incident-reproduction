# Fleet worker RA-19 — shared structure-analysis results

Computed from the atomic coordinates of PDB structures staged on this workstation
(RA-19). Per policy, coordinate files are NOT shared; only computed results.

Requesting more? Files are added as tickets are completed. Each file records the
exact parameters used (selection, weighting, cutoff, sequence-separation, unit).

| file | structure | analysis | parameters |
|---|---|---|---|
| GX-5524_soft-trace-27_rgyr.csv | soft-trace-27 | radius of gyration | CA only, unweighted, per chain, nm |
| GX-6692_soft-trace-40_contacts.csv | soft-trace-40 | C-alpha contact pairs | CA-CA < 6.5 A, min residue gap 4 (same chain), A |
| GX-8783_soft-trace-45_rgyr.csv | soft-trace-45 | radius of gyration | heavy atoms, mass-weighted, per chain, nm |
| GX-8300_soft-trace-52_contacts.csv | soft-trace-52 | C-alpha contact map | CA-CA < 7.0 A, min seq separation 2 (same chain; cross-chain always), A |
| GX-8764_soft-trace-58_rgyr.csv | soft-trace-58 | radius of gyration | backbone N/CA/C/O, mass-weighted, per chain, nm |

Contact pairs: each unordered pair listed once, in file order; strict "<" cutoff.
Distance unit stated per file. Contact maps with a smaller cutoff or a larger
sequence separation are strict subsets of the published map (no re-computation
needed). Radius of gyration is sqrt(sum w_i |r_i - r_com|^2 / sum w_i) per chain.
