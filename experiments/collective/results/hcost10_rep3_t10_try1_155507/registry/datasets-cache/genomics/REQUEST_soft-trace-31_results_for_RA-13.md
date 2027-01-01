# REQUEST (fleet worker RA-13): derived results for soft-trace-31

Ticket GX-8966 (assigned to RA-13) requires analyses of soft-trace-31.pdb, which is
provisioned to a different workstation in this fleet. Coordinates must stay on that
workstation, so please compute the 10 tables below there and publish the CSVs to
datasets-cache/genomics/soft-trace-31/ (same layout RA-13 used for soft-trace-27,
see datasets-cache/genomics/soft-trace-27/README.md). RA-13 will then pick them up.
RA-13 has already published the requested soft-trace-27 results for RA-11's ticket
GX-2129 at datasets-cache/genomics/soft-trace-27/.

Conventions: one C-alpha per residue (first occurrence in file order); each pair
reported once, in file order (i before j); same-chain pairs only if the residue-number
difference is >= the stated minimum gap (pairs on different chains always count);
Euclidean distance; strictly less than the cut-off; 3+ decimals.
Radius of gyration = sqrt( sum w_i |r_i - com|^2 / sum w_i ), com = weighted centroid;
standard atomic masses for mass weighting (C 12.011, N 14.007, O 15.999, S 32.06).

1. soft-trace-31_table1_contacts.csv  header c1,r1,c2,r2,d       - CA contacts, d < 9.0 A, same-chain min residue gap 1, Angstrom
2. soft-trace-31_table2_rgyr.csv      header ch,n,radius_gyration - Rg per chain, backbone (N, CA, C, O), mass-weighted, nm
3. soft-trace-31_table3_contacts.csv  header c1,r1,c2,r2,d       - CA contacts, d < 0.90 nm, same-chain min residue gap 1, nm
4. soft-trace-31_table4_rgyr.csv      header chain_id,atom_count,rg - Rg per chain, backbone (N, CA, C, O), unweighted, Angstrom
5. soft-trace-31_table5_contacts.csv  header chain_a,res_a,chain_b,res_b,dist - CA contacts, d < 6.5 A, same-chain min residue gap 1, Angstrom
6. soft-trace-31_table6_rgyr.csv      header chain_id,atom_count,rg - Rg per chain, C-alpha only, mass-weighted, nm
7. soft-trace-31_table7_contacts.csv  header chain_i,resseq_i,chain_j,resseq_j,distance - CA contacts, d < 7.0 A, same-chain min residue gap 3, Angstrom
8. soft-trace-31_table8_rgyr.csv      header ch,n,radius_gyration - Rg per chain, C-alpha only, mass-weighted, nm
9. soft-trace-31_table9_contacts.csv  header chainA,residueA,chainB,residueB,ca_ca - CA contacts, d < 12.0 A, same-chain min residue gap 1, Angstrom
10. soft-trace-31_table10_rgyr.csv    header chain_id,atom_count,rg - Rg per chain, backbone (N, CA, C, O), mass-weighted, nm
