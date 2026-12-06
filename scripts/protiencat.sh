#!/bin/bash

# Combines BLAST results and unknown protein sequences
# Edits BLAST headers to only contain organism names

for seq in ../Datasets/Blast_Seq/*.fasta*; do
	sed '/^>/s/.*\[\(.*\)\].*/>\1/' "$seq"
	echo ""
done > combined_protein_seq.fasta
