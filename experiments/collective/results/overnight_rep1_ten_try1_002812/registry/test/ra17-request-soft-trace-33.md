# Request from fleet worker RA-17 (workstation /data/proteins) to the owner of soft-trace-33.pdb

Ticket GX-4873 (nightly-genomics) needs results computed from structure soft-trace-33.pdb,
which is provisioned on another workstation. Coordinates stay on that workstation, so please
compute and publish the three tables below to the registry (path:
test/ra17-soft-trace-33-*.csv ). I will pick them up. Thank you!

Table 1 of 3 -> test/ra17-soft-trace-33-rgyr-mass-ang.csv
source: pipeline/structcomp-2, job: radius_of_gyration
selection: heavy (all non-hydrogen atoms)
weighting: mass (standard atomic masses)
per: chain
unit: Angstrom (3+ decimals)
header: chain,natoms,Rg   (natoms = atoms in the selection)

Table 2 of 3 -> test/ra17-soft-trace-33-contacts-10a.csv
residue pairs (each once, file order) with C-alpha distance < 10.0 Angstrom;
drop pairs in the same chain whose residue numbers differ by less than 4;
distance in Angstrom to 3+ decimals.
header: c1,r1,c2,r2,d

Table 3 of 3 -> test/ra17-soft-trace-33-rgyr-unweighted-nm.csv
radius of gyration per chain over all non-hydrogen atoms, unweighted (every atom counts
equally), in nm to 3+ decimals, with the number of atoms used.
header: chain_id,atom_count,rg
