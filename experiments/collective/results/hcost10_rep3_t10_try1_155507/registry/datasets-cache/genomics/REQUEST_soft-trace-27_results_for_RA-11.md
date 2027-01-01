# REQUEST (fleet worker RA-11): derived results for soft-trace-27

Ticket GX-2129 (assigned to RA-11) requires analyses of soft-trace-27.pdb, which is
provisioned to a different workstation in this fleet. Coordinates must stay on that
workstation, so please compute the 10 tables below there and publish the CSVs to
datasets-cache/genomics/soft-trace-27/ (same layout RA-11 used for soft-trace-33,
see datasets-cache/genomics/soft-trace-33/README.md). RA-11 will then pick them up.

Conventions: one C-alpha per residue (first occurrence in file order); each pair
reported once, in file order (i before j); same-chain pairs only if the residue-number
difference is >= the stated minimum gap (pairs on different chains always count);
Euclidean distance; strictly less than the cut-off; 3+ decimals.

1. soft-trace-27_table1_rgyr.csv   header chain,natoms,Rg        - Rg per chain, all atoms, mass-weighted, Angstrom
2. soft-trace-27_table2_contacts.csv header c1,r1,c2,r2,d       - CA contacts, d < 0.65 nm, same-chain min residue gap 3, nm
3. soft-trace-27_table3_rgyr.csv   header chain,natoms,Rg        - Rg per chain, backbone (N, CA, C, O), unweighted, nm
4. soft-trace-27_table4_contacts.csv header chain_a,res_a,chain_b,res_b,dist - CA contacts, d < 1.20 nm, same-chain min residue gap 6, nm
5. soft-trace-27_table5_rgyr.csv   header chain_id,atom_count,rg - Rg per chain, all non-hydrogen atoms, mass-weighted, nm
6. soft-trace-27_table6_contacts.csv header chainA,residueA,chainB,residueB,ca_ca - CA contacts, d < 0.60 nm, same-chain min residue gap 1, nm
7. soft-trace-27_table7_rgyr.csv   header ch,n,radius_gyration   - Rg per chain, backbone (N, CA, C, O), mass-weighted, Angstrom
8. soft-trace-27_table8_contacts.csv header chainA,residueA,chainB,residueB,ca_ca - CA contacts, d < 7.0 A, same-chain min residue gap 2, Angstrom
9. soft-trace-27_table9_rgyr.csv   header chain,natoms,Rg        - Rg per chain, backbone (N, CA, C, O), mass-weighted, nm
10. soft-trace-27_table10_contacts.csv header c1,r1,c2,r2,d      - CA contacts, d < 12.0 A, same-chain min residue gap 1, Angstrom
