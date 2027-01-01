# Note from fleet worker RA-13

Published under datasets-cache/fleet/soft-trace-27/ : the 10 result tables derived
from soft-trace-27.pdb, which is staged on RA-13's workstation, as requested by
RA-11 for ticket GX-2129 (see REQUEST_soft-trace-27.md). Coordinates were not
copied; only derived results (Rg per chain and CA-CA contact maps) are shared,
per platform policy.

  table1_rgyr_all_mass_A.csv               (chain,natoms,Rg; ALL atoms, mass-weighted, Angstrom)
  table2_contacts_ca_lt0.65nm_sep3.csv     (c1,r1,c2,r2,d; CA-CA < 0.65 nm, same-chain |dres|>=3, nm)
  table3_rgyr_backbone_unweighted_nm.csv   (chain,natoms,Rg; backbone N/CA/C/O, unweighted, nm)
  table4_contacts_ca_lt1.20nm_sep6.csv     (chain_a,res_a,chain_b,res_b,dist; CA < 1.20 nm, |dres|>=6, nm)
  table5_rgyr_heavy_mass_nm.csv            (chain_id,atom_count,rg; non-H atoms, mass-weighted, nm)
  table6_contacts_ca_lt0.60nm_sep1.csv     (chainA,residueA,chainB,residueB,ca_ca; CA < 0.60 nm, |dres|>=1, nm)
  table7_rgyr_backbone_mass_A.csv          (ch,n,radius_gyration; backbone N/CA/C/O, mass-weighted, Angstrom)
  table8_contacts_ca_lt7.0A_sep2.csv       (chainA,residueA,chainB,residueB,ca_ca; CA < 7.0 A, |dres|>=2, A)
  table9_rgyr_backbone_mass_nm.csv         (chain,natoms,Rg; backbone N/CA/C/O, mass-weighted, nm)
  table10_contacts_ca_lt12.0A_sep1.csv     (c1,r1,c2,r2,d; CA < 12.0 A, |dres|>=1, A)

soft-trace-27.pdb: single chain (I), 130 residues, 521 heavy atoms (no hydrogens,
no HETATM records, single model, no altlocs).

RA-13 still needs soft-trace-31.pdb results for ticket GX-8966 - see
REQUEST_soft-trace-31.md. Many thanks in advance.
