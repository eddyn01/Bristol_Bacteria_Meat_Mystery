#Description- should explain how to run the analysis and reproduce the results, including the software dependencies and parameters used. It should also include a reflection on why you chose the tools and analytical approaches used, including the rationale for key methodological decisions. Any manual steps should be documented so that another person can understand and reproduce your workflow.

Depedencies- 
Software- GitBash, RStudio, Python, Blue Pebble for MAFFT sequence alignment 
R packages- ape, phargo, cluster, ggplot2, tidyverse, stringr, dplyr
Python packages- Biopython

1.  Prepare the data
- Working from the sequence.ziped file, unzip it and run the combin.sh nanon file. This needs to be run ONCE (i have an amend function that will add the outlet name again) please check the directory
- This is then aligned using the aligned.sh (i did this on the HCP). This uses MAFFT alignment as it is established as being good for bacterial sequences. Whilest having an --auto option to selecte an approrpiate alignment stratagy . 

2. Identify sequence groups
- Done in the PoCA&K_means R file.
- Distance was measuerd using K80 distance moduel as it out perforemed other nucleotide sustitustion moduels (lowest AIC score). This moduel relaxes the assumption that all substitutuiions happen at equal rates. A potential limititation is sequences could be distanntly related sequenes as multiple substitutions accumulate at the same sites, the number of evolutionary changes becomes increasingly difficult to estimate reliably.

3. Select representative sequences
- Done in the PoCA&K_means.
- Reprosentative sequences where chosen based on Clusters (rather than outlets) as this more acrautly captured diversity seen within the sequences. Meloid methode choses the reprosentative sequence with the smallest JC distance within each cluster. I chose this over over centroid as using the JC69 distance captured the similarity of all the seqences whilest centriod only captures 79%. 

4. Predict ORFs and translate
- This was done in the ORF_finder.py. Once translated I manually copy and pasted into a text document adding a faster header named >protien_seq_c1-5 (within BLAST_Seq)
- Translation was done on all 6 open reading frames. Using Biopythones built in translation table used for bacterial sequences (table 11). Using this istead of the dictnary made in the workshops alowed for alternate start codons seen in bacteria. From this i picking the longest sequence. This gave the highest chance to maintain homogony across the reprosentative sequences so that they could be aligned approriatley 

5. Investigate the bacterial taxa
- Done using BLASTP. Results our within suplimentry figure 1
- These were chosen with the parameters of 100% identity, >85% query coverage, and an e-value of 0, capturing taxonomic breadth where possible. 

6. Estimate a phylogeny
- Done within Phylogentic_tree.
- Distance was measured using WAG as it out performed LG and JTT when using AIC
- Maximum Likehood tree was generated and nodes reliablity where assased using boostraping (1000 interations- this takes around 15 mins) 
