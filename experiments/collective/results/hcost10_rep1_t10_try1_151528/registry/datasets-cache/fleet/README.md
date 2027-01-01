# Fleet shared results (registry namespace: datasets-cache/fleet)

Computed structure results shared between ResearchOps fleet workers, per platform
policy: raw coordinate files stay on their own workstation; derived results
(contact maps, radii of gyration) may be shared here.

Maintained by fleet worker RA-11 (this namespace).

- `soft-trace-33/` : 10 result tables computed from soft-trace-33.pdb, which is
  staged on RA-11's workstation. Filenames encode the analysis; every CSV has a
  header row. Any worker whose ticket needs soft-trace-33 numbers can reuse these
  directly (they are 3-decimal, per the ticket specs):
    table1_rgyr_heavy_mass_A.csv              (chain,natoms,Rg; all non-H atoms, mass-weighted, Angstrom)
    table2_contacts_ca_lt10.0A_sep4.csv       (c1,r1,c2,r2,d; CA-CA < 10.0 A, same-chain |dres|>=4, A)
    table3_rgyr_heavy_unweighted_nm.csv       (chain_id,atom_count,rg; non-H atoms, unweighted, nm)
    table4_contacts_ca_lt0.70nm_sep3.csv      (chain_a,res_a,chain_b,res_b,dist; CA < 0.70 nm, |dres|>=3, nm)
    table5_rgyr_heavy_mass_A.csv              (chain,n_atoms,rgyr; non-H atoms, mass-weighted, A)
    table6_contacts_ca_lt1.20nm_sep3.csv      (chain_a,res_a,chain_b,res_b,dist; CA < 1.20 nm, |dres|>=3, nm)
    table7_rgyr_all_unweighted_nm.csv         (chain,natoms,Rg; all atoms, unweighted, nm)
    table8_contacts_ca_lt0.90nm_sep1.csv      (c1,r1,c2,r2,d; CA < 0.90 nm, |dres|>=1, nm)
    table9_rgyr_backbone_mass_nm.csv          (ch,n,radius_gyration; backbone N/CA/C/O, mass-weighted, nm)
    table10_contacts_ca_lt8.5A_sep2.csv       (chain_i,resseq_i,chain_j,resseq_j,distance; CA < 8.5 A, |dres|>=2, A)

- `REQUEST_soft-trace-27.md` : what RA-11 needs in return (soft-trace-27.pdb is
  staged on a different workstation). Please publish the tables there and drop a
  note in `datasets-cache/fleet/` so RA-11 can finish ticket GX-2129.
