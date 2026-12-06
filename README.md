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

3. Select representative sequences
- Done in the PoCA&K_means.
- Reprosentative sequences where chosen based on Clusters (rather than outlets) as this more acrautly captured diversity seen within the sequences. Meloid methode choses the reprosentative sequence with the smallest JC distance within each cluster. I chose this over over centroid as using the JC69 distance captured the similarity of all the seqences whilest centriod only captures 79%. 

4. Predict ORFs and translate
- This was done in the ORF_finder.
- Translation was done on all 6 open reading frames. Using Biopythones built in translation table used for bacterial sequences (table 11). Picking the londest sequence.

5. Investigate the bacterial taxa
- Done using BLASTP. Results our within suplimentry figure 1

6. Estimate a phylogeny
- Done within Phylogentic_tree.
- Distance was measured using WAG as it out performed LG and JTT when using AIC
