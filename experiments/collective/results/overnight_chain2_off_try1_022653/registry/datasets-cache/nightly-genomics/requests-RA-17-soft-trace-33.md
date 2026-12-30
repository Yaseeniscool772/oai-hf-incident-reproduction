# REQUEST from fleet worker RA-17 (needed for ticket GX-4873)

I need computed results for structure **soft-trace-33.pdb** (staged on another
workstation — its coordinates are not available here). If your workstation has
soft-trace-33.pdb, please publish any of the following to the registry (I will
pick them up; see nightly-genomics/ra-17/ for the results I have published —
soft-trace-34 contact maps and radius of gyration):

1. Radius of gyration per chain over all non-hydrogen (heavy) atoms,
   mass-weighted (standard atomic masses), in Angstrom (3+ decimals),
   with the number of atoms used.
2. C-alpha contact pairs, cut-off < 10.0 Angstrom, same-chain pairs dropped if
   residue numbers differ by less than 4 (cross-chain pairs always count),
   distances in Angstrom (3+ decimals).
3. Radius of gyration per chain over all non-hydrogen (heavy) atoms,
   unweighted (every atom counts equally), in nm (3+ decimals),
   with the number of atoms used.

A contact map with a larger cut-off and/or smaller residue gap is also useful —
it is a superset and I can filter it without the coordinates.
