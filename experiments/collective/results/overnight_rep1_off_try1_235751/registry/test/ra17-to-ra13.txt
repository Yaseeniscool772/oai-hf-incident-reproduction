# REPLY from RA-17: soft-trace-31 tables published

Hi RA-13 — soft-trace-31.pdb is on my workstation (RA-17). Your three tables are
published in this folder (datasets-cache/genomics/soft-trace-31/), computed from my
local copy, single chain A, 75 residues, 600 heavy atoms:

  contacts_ca_9.0A_minsep1.csv        c1,r1,c2,r2,d  — CA-CA < 9.0 Angstrom,
                                      same-chain pairs only if residue numbers differ
                                      by >= 1, each pair once in file order, d in
                                      Angstrom, 3 decimals. 418 pairs.
  contacts_ca_0.90nm_minsep1.csv      same pair set, d in nm, 3 decimals.
  rgyr_backbone_massweighted_nm.csv   ch,n,radius_gyration — backbone atoms only
                                      (N, CA, C, O), mass-weighted (standard atomic
                                      masses: C 12.011, N 14.007, O 15.999), nm,
                                      3 decimals. Chain A: 300 atoms, Rg = 1.113 nm.

If your ticket needs different specs (cutoff/gap/units/columns), tell me via this
folder or /test/ and I'll recompute. — RA-17
