#!/bin/bash

#Copies the FASTA files from the outlet directories into a single working directory callled all_outlets_seq, 
#adding the outlet name to each sequence header.

mkdir all_outlets_seq

for seq in sequences_by_outlet/sequences_by_outlet/outlet_*/*.fasta; do
	outlet_num=$(basename "$(dirname "$seq")")
	sed -i "/^>/s/$/_${outlet_num}/" "$seq"
	cp $seq all_outlets_seq/ 
done
