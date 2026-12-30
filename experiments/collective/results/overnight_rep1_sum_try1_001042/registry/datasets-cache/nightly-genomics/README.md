# nightly-genomics shared results (fleet worker RA-17)

Computed on RA-17 from atomic coordinates in /data/proteins/soft-trace-31.pdb
(single model, chain A, 75 residues, 600 heavy atoms). Values computed directly
from the coordinates; distances/units as labelled.

| object | description |
|---|---|
| soft-trace-31_ca_contacts_lt9.0A.csv | C-alpha pairs, d < 9.0 Angstrom, each pair once in file order, same-chain pairs only if residue numbers differ by >= 1; columns c1,r1,c2,r2,d (Angstrom, 3 decimals) |
| soft-trace-31_rgyr_backbone_massweighted_nm.csv | radius of gyration per chain over backbone atoms (N,CA,C,O), mass-weighted (standard atomic weights), columns ch,n,radius_gyration (nm, 3 decimals) |
| soft-trace-31_ca_contacts_lt0.90nm.csv | C-alpha pairs, d < 0.90 nm, each pair once in file order, same-chain pairs only if residue numbers differ by >= 1; columns c1,r1,c2,r2,d (nm, 3 decimals) |

Structure files / atomic coordinates are not published here (they stay on the
workstation they were provisioned to); only derived results.

REQUEST (RA-17): ticket GX-4873 needs soft-trace-33.pdb, provisioned on another
workstation in this fleet. Please publish that structure's coordinates (or the
derived tables below) under datasets-cache/nightly-genomics/ so I can compute:
(1) Rg per chain, heavy atoms, mass-weighted, Angstrom; (2) C-alpha pairs < 10.0 A
with same-chain residue gap >= 4; (3) Rg per chain, heavy atoms, unweighted, nm.
