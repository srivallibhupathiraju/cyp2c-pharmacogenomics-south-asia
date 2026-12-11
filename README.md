# CYP2C9 and CYP2C19 pharmacogenomics in South Asian populations

Analysis of clinically important CYP2C9 and CYP2C19 variants across five South
Asian populations from the 1000 Genomes Project, with comparison to European,
East Asian, African and American populations.

## Summary

- Allele frequencies for five clinically actionable variants across nine populations
- Haplotype and star-allele reconstruction from phased genotypes
- CPIC metaboliser phenotype assignment
- Combined CYP2C9 + CYP2C19 burden per individual
- Structural mapping onto the CYP2C9 crystal structure (PDB 1R9O)
- Cross-species conservation analysis

## Populations

| Code | Population | Country | n (unrelated) |
|------|-----------|---------|---------------|
| BEB | Bengali | Bangladesh | 86 |
| GIH | Gujarati | India | 103 |
| ITU | Telugu | India | 102 |
| PJL | Punjabi | Pakistan | 96 |
| STU | Sri Lankan Tamil | Sri Lanka | 102 |

Compared against EUR (503), EAS (504), AFR (661) and AMR (347).

## Variants analysed

| Star allele | rs ID | chr10 (GRCh38) | Change |
|-------------|-------|----------------|--------|
| CYP2C19*17 | rs12248560 | 94,761,900 | C>T |
| CYP2C19*3 | rs4986893 | 94,780,653 | G>A |
| CYP2C19*2 | rs4244285 | 94,781,859 | G>A |
| CYP2C9*2 | rs1799853 | 94,942,290 | C>T, R144C |
| CYP2C9*3 | rs1057910 | 94,981,296 | A>C, I359L |

## Key results

- South Asians show the highest worldwide frequency of both CYP2C9*3 (9.8-13.1%)
  and CYP2C19*2 (32.6-41.2%)
- 51.4-65.7% of South Asians are predicted CYP2C19 intermediate or poor metabolisers
- ~11% carry reduced function in both genes, significantly fewer than expected under
  independence (OR = 0.42, p = 3.2e-05), consistent with linkage across the CYP2C cluster
- CYP2C9*3 frequencies replicate Nizamuddin et al. 2021 to one decimal place in all
  five populations

## Data

Not included in this repository. Download from:

- Genotypes: 1000 Genomes 30x GRCh38 phased panel, chr10
  `ftp://ftp.1000genomes.ebi.ac.uk/vol1/ftp/data_collections/1000G_2504_high_coverage/working/20220422_3202_phased_SNV_INDEL_SV/`
- Sample metadata: `20130606_g1k_3202_samples_ped_population.txt`
- Structure: PDB 1R9O
- Protein sequences: UniProt P11712 and orthologs

## Requirements

bcftools, samtools, mafft, seqkit, Python 3.11 with pandas, scipy, matplotlib, seaborn, biopython

## Scripts

| Script | Does |
|--------|------|
| `haplotypes.py` | CYP2C9 haplotype reconstruction |
| `haplotypes_c19.py` | CYP2C19 haplotype reconstruction |
| `phenotypes.py` | CPIC phenotype assignment and combined burden |
| `heatmap.py` | Allele frequency heatmap |
| `haplotype_bars.py` | CYP2C19 haplotype composition |

## Limitations

- ~100 individuals per population; within-South-Asia differences are not
  statistically significant at this sample size
- GIH, ITU and STU are diaspora samples (Houston, UK)
- Four of eight South Asian countries represented; no data for Nepal, Bhutan,
  Afghanistan or the Maldives
- India represented by two populations only
- PJL sampled in Lahore, Pakistan; Indian Punjabi populations are not represented

## Author

Srivalli Bhupathiraju
