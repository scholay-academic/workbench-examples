# Methods

## Participants

Participants were recruited from all pupils in grades 1–6 of a primary school in northern China. [TBD: year and months of data collection.] [TBD: ethics approval (committee and approval number) and how parents' consent and children's assent were obtained.]

Screening proceeded in three stages. First, parents of all pupils completed an online version of the ARS-IV through the Wenjuanxing platform. Questionnaires completed implausibly quickly were removed, leaving 1,830 valid questionnaires. Second, 121 children met the ARS-IV criteria for ADHD (see *Rating scale*); 23 of them showed only mild symptoms and were excluded, leaving 98 children with marked ADHD symptoms (63 boys, 35 girls; 5.4% of the screened sample). Third, the class teachers of these 98 children completed the SNAP-IV and the Conners rating scale, and [TBD: exact number; the original report says "more than 10"] children with probable conduct disorder, learning disorder or intellectual disability were excluded. Of the 1,830 children, 25 had a previous diagnosis of ADHD, 21 of whom had taken medication; nearly all children in the ADHD-symptom group had no previous diagnosis or medication. [TBD: confirm whether any child in the experimental sample had a diagnosis or medication history.]

The ADHD-symptom group (n = [TBD]) consisted of children in grades 2–6 from the screened group who took part in the experiment. Typically developing children (n = [TBD]) from the same grades served as controls. [TBD: how controls were selected and matched; whether they were screened as below threshold on the ARS-IV.] [TBD: final sample by group, sex and grade (original-report Table 4-1 reports 142 children, 70 and 72, but other analyses use 144 and 129), with every exclusion and its reason. The re-checked raw data contain complete 8 × 20 records for 151 candidate IDs; IDs excluded in the original analysis for contamination or extreme values were not recorded.] Because the groups were defined by screening rather than clinical diagnosis, we refer to them as children with elevated ADHD symptoms.

## Rating scale

The ARS-IV comprises 18 items corresponding to the DSM symptoms of ADHD: nine for inattention and nine for hyperactivity/impulsivity. Parents rate each item from 0 (never or rarely) to 3 (very often). Following the scale's scoring rules, a child was considered to meet criteria when the mean item score was 1.6 or above, or between 1.1 and 1.5 with at least five of the 18 items rated 2 or 3 [TBD: reconcile these cut-offs with the classification note under original-report Table 5-2, which uses 1.0–1.5]. Subscale scores (mean item score for inattention and for hyperactivity/impulsivity) and the total score were used in Study 2. In the screened sample, mean scores were 0.62 (SD = 0.44) for inattention, 0.34 (SD = 0.38) for hyperactivity/impulsivity and 0.48 (SD = 0.38) in total. [TBD: version and source of the Chinese ARS-IV; its reliability in this sample.]

## n-back task

The task was programmed in PsychoPy [TBD: exact version; the original report gives "2022.5"] with Python 3.10 and run as a stand-alone program on the school's computers (Windows 7, 17-inch AOC LCD monitor, Lenovo keyboard), in full-screen mode. Stimuli were pictures of 70 × 70 pixels [TBD: picture source; the original report names "the Freeform platform"] presented at random positions in a 3 × 3 grid of 500 × 500 pixels.

On each trial, children decided whether the current picture was the same as the one presented *n* trials earlier, pressing F for "same" and J for "different". Match and non-match trials were presented in a ratio of 1:3, in random order. Each response was followed immediately by feedback ("Correct!" or "Wrong!" in Chinese, with distinct tones). The task was self-paced.

Three factors were manipulated within subjects:

- *Information load*: 1-back (low) or 2-back (high).
- *Novelty*: pictures were drawn with replacement from a set of 9 (low) or 18 (high) pictures, so that a larger set made each picture less familiar.
- *Interference*: between pictures, a fixation cross appeared at the centre of the screen (no interference) or was replaced by an arrow pointing in a random direction (interference). Because picture positions were unpredictable, the arrow could prime attention towards a wrong location and had to be ignored.

The 2 × 2 × 2 design gave eight conditions, each presented as a block of 20 trials (160 trials in total) in random order, with 30 s rest between blocks. Instructions explained the 1-back and 2-back rules only; the novelty and interference manipulations were not mentioned. [TBD: number of practice trials; stimulus duration and inter-stimulus interval, which the original report does not give.]

## Procedure

Testing took place in the school's computer room. Children were numbered and tested in random order. An experimenter explained the n-back rules to each group of children in a preparation room and checked their understanding; children then entered their details, read the on-screen instructions, completed a practice block and began the task by pressing the space bar. Experimenters and children were unaware of the study's hypotheses and of the children's group membership [TBD: confirm that experimenters were blind to group]. Each child chose a small gift at the end.

## Data processing and analysis

Responses, reaction times (RTs, in seconds), conditions and trial numbers were recorded for each trial. For each child and condition, hits, misses, false alarms and correct rejections were counted, and the following measures were computed:

- *Accuracy*: proportion of correct responses.
- *d′* = z(hit rate) − z(false-alarm rate), the ability to discriminate matches from non-matches.
- *c* = −[z(hit rate) + z(false-alarm rate)] / 2, the response criterion. [TBD: correction applied to hit and false-alarm rates of 0 or 1.]
- *IES* = mean RT on correct trials / proportion correct; higher values indicate lower efficiency (Bruyer & Brysbaert, 2011).

[TBD: exclusion rules for trials and participants, stated so they can be reproduced. The original report reports treatment of missing values and outliers without a rule; in an earlier summary sheet, 52 RTs were truncated at 5 s.]

In Study 1, the groups were compared with independent-samples t tests on each measure averaged across conditions, and with mixed-design repeated-measures analyses of variance (ANOVAs) with group as the between-subjects factor and load, novelty and interference as within-subjects factors. Significant interactions with group were followed by estimated marginal means. In Study 2, Pearson correlations were computed between ARS-IV scores and n-back measures, first across all participants for measures averaged over conditions, then within the ADHD-symptom group for each of the eight conditions. [TBD: one-tailed tests were used for the condition-level correlations in the original report; decide whether to keep them, and how to correct for the 96 condition-level tests.] Analyses were run in SPSS [TBD: version]. The significance level was .05.
