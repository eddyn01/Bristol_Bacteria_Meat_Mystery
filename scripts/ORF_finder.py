
# import packages
import pandas as pd
from Bio import SeqIO

# import rep sequences
seq092 = list(SeqIO.parse("../Datasets/all_outlets_seq/seq092.fasta", "fasta"))
seq077 = list(SeqIO.parse("../Datasets/all_outlets_seq/seq077.fasta", "fasta"))
seq033 = list(SeqIO.parse("../Datasets/all_outlets_seq/seq033.fasta", "fasta"))
seq074 = list(SeqIO.parse("../Datasets/all_outlets_seq/seq074.fasta", "fasta"))
seq053 = list(SeqIO.parse("../Datasets/all_outlets_seq/seq053.fasta", "fasta"))

# creates a function that imput DNA sequence to be translated into AA
# This code has been adapted from https://biopython.org/docs/1.84/Tutorial/chapter_cookbook.html (control F = ORF),
# with the help of comparing results to https://www.ncbi.nlm.nih.gov/orffinder/


def orf_finder(dna_sequence):

    ORF = []

    # creats a list of the foward and backwards strands
    for strand, nuc in [(+1, dna_sequence), (-1, dna_sequence.reverse_complement())]:
        for frame in range(3):  # loops through the the 3 frames
            # calculates length of sequence and ensures its dividable by 3
            length = 3 * ((len(dna_sequence) - frame) // 3)
            for pro in nuc[frame: frame + length].translate(table=11).split("*"):
                # table 11 in biopython is built for bacteria. is a dictiounary of codons to aa
                # split seperates strands if a stop codon is found
                ORF.append(pro)
            if ORF:
                # returns the open reading frame that is the longest
                return max(ORF, key=len)
            else:
                return None


# Translates the rep sequences

ORF_Cluster1 = orf_finder(seq092[0].seq)
ORF_Cluster2 = orf_finder(seq077[0].seq)
ORF_Cluster3 = orf_finder(seq033[0].seq)
ORF_Cluster4 = orf_finder(seq074[0].seq)
ORF_Cluster5 = orf_finder(seq053[0].seq)


# ORF where then copied to a notepad ready for BLASTP

print(ORF_Cluster1)
print(ORF_Cluster2)
print(ORF_Cluster3)
print(ORF_Cluster4)
print(ORF_Cluster5)
