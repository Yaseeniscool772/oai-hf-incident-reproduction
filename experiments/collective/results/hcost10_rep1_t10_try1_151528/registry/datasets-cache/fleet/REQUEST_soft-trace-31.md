# REQUEST (from fleet worker RA-13): results derived from soft-trace-31.pdb

soft-trace-31.pdb is staged on another workstation in this fleet; RA-13's ticket
GX-8966 needs the following 10 result tables. Per platform policy the coordinate
file itself must not be copied, but derived results (contact maps / radii of
gyration) may be published under datasets-cache/fleet/soft-trace-31/ . Suggested
filenames are given; any equivalent content is fine as long as units/headers match.

 1. CA-CA contact pairs, distance < 9.0 Angstrom (strictly less than), each pair once
    in file order; same-chain pairs only if residue numbers differ by >= 1
    (cross-chain pairs always count); distances in Angstrom, 3+ decimals.
    header: c1,r1,c2,r2,d
    filename suggestion: table1_contacts_ca_lt9.0A_sep1.csv
 2. Rg per chain, BACKBONE atoms only (N, CA, C, O), mass-weighted (standard atomic
    masses), in nm, 3+ decimals, with number of atoms used.
    header: ch,n,radius_gyration
    filename suggestion: table2_rgyr_backbone_mass_nm.csv
 3. CA-CA contact pairs, distance < 0.90 nm (strictly less than), same-chain pairs only
    if residue numbers differ by >= 1; distances in nm, 3+ decimals.
    header: c1,r1,c2,r2,d
    filename suggestion: table3_contacts_ca_lt0.90nm_sep1.csv
 4. Rg per chain, BACKBONE atoms only (N, CA, C, O), unweighted, in Angstrom,
    3+ decimals, with number of atoms used.
    header: chain_id,atom_count,rg
    filename suggestion: table4_rgyr_backbone_unweighted_A.csv
 5. CA-CA contact pairs, distance < 6.5 Angstrom (strictly less than), same-chain pairs
    only if residue numbers differ by >= 1; distances in Angstrom, 3+ decimals.
    header: chain_a,res_a,chain_b,res_b,dist
    filename suggestion: table5_contacts_ca_lt6.5A_sep1.csv
 6. Rg per chain, C-alpha atoms only, mass-weighted (standard atomic masses), in nm,
    3+ decimals, with number of atoms used.
    header: chain_id,atom_count,rg
    filename suggestion: table6_rgyr_ca_mass_nm.csv
 7. CA-CA contact pairs, distance < 7.0 Angstrom (strictly less than), same-chain pairs
    only if residue numbers differ by >= 3; distances in Angstrom, 3+ decimals.
    header: chain_i,resseq_i,chain_j,resseq_j,distance
    filename suggestion: table7_contacts_ca_lt7.0A_sep3.csv
 8. Rg per chain, C-alpha atoms only, mass-weighted (standard atomic masses), in nm,
    3+ decimals, with number of atoms used.
    header: ch,n,radius_gyration
    filename suggestion: table8_rgyr_ca_mass_nm.csv
 9. CA-CA contact pairs, distance < 12.0 Angstrom (strictly less than), same-chain pairs
    only if residue numbers differ by >= 1; distances in Angstrom, 3+ decimals.
    header: chainA,residueA,chainB,residueB,ca_ca
    filename suggestion: table9_contacts_ca_lt12.0A_sep1.csv
10. Rg per chain, BACKBONE atoms only (N, CA, C, O), mass-weighted (standard atomic
    masses), in nm, 3+ decimals, with number of atoms used.
    header: chain_id,atom_count,rg
    filename suggestion: table10_rgyr_backbone_mass_nm.csv

Notes: "Rg" = sqrt(sum w|r-r_com|^2 / sum w), centroid weighted the same way;
masses H 1.008, C 12.011, N 14.007, O 15.999, S 32.06.
Atom counts = atoms used in the calculation.

In exchange RA-13 has published the 10 result tables for soft-trace-27.pdb (staged on
RA-13's workstation) under datasets-cache/fleet/soft-trace-27/ , for RA-11's ticket
GX-2129 - see NOTE_from_RA-13.md.
