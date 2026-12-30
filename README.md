# DNA RNA Analyzer

A Python program that analyzes DNA sequences using custom-built tools, without using Biopython. Sequences can be read from a FASTA file or fetched directly from NCBI.

## What it does

- Fetches a sequence directly from NCBI using an accession number, with optional start and stop positions for CDS
- Parses the FASTA header into accession, CDS location (if present) and description
- Shows sequence length
- Shows base count and base percentage (A, T, G, C, N)
- Calculates GC content
- Generates the reverse complement
- Converts DNA to RNA
- Splits the sequence into codons
- Counts stop codons (TAA, TAG, TGA) in reading frame 1
- Translates a CDS into protein using a standard codon table
    - Stops translation at the first stop codon
    - Uses `X` for unknown codons such as `NNN`
- Compares the beta-globin (HBB) protein of humans with other species and calculates percentage similarity
- Compares DNA sequences base by base and highlights the positions where they differ
- Saves colour-coded graphs and sequence alignments using matplotlib
    - Base composition graph
    - Stop codon count graph
    - HBB protein similarity graph
    - Human vs chimpanzee HBB DNA alignment

## HBB protein similarity with human

| Species | Similarity |
|---|---|
| Chimpanzee | 100.00% |
| Mouse | 80.27% |
| Chicken | 69.39% |
| Zebrafish | 49.66% |

![HBB similarity graph](visualization/hbb_similarity_graph.png)

The closer the evolutionary relationship, the more similar the protein. About half of it has not changed from fish to human.

## Human vs chimpanzee HBB DNA

The human and chimpanzee HBB proteins are 100% identical, so I compared their DNA coding sequences base by base.

Out of 444 bases, only 1 base is different, at position 9:

- Human: `CAT`
- Chimpanzee: `CAC`

Both codons code for histidine, so the protein does not change. This is a synonymous change.

![Human vs chimpanzee HBB alignment](visualization/human_chimp_hbb_alignment.png)

First 30 bases of the coding sequence. The differing base at position 9 is shown in red.

## Project structure

- `main_2.py` : main program
- `hbb_comparison.py` : compares human HBB protein with chimpanzee, mouse, chicken and zebrafish
- `tools_dna/` : analysis functions, one tool per file
    - `fetchfasta.py` : fetching a sequence from NCBI by accession number
    - `dna_validator.py` : FASTA validation
    - `dna_length.py` : sequence length
    - `base_count.py` : base counting
    - `base_percentage.py` : base percentage
    - `gc_content.py` : GC content
    - `reverse_comp.py` : reverse complement
    - `dna_to_rna.py` : DNA to RNA conversion
    - `seq_to_codon.py` : splitting DNA/RNA into codons
    - `codon_table.py` : standard codon table
    - `stopcodon_count.py` : stop codon counting
    - `cds_translate.py` : translating codons into protein
- `Samples/` : sample FASTA files
    - `Enterobacteria_phage.txt`
    - `HBB.txt`
    - `HBB_CDS_NM_000518.5.fasta`
    - `U49845_yeast.fasta`
- `visualization/` : graph scripts and saved graphs
    - `Base_Composition_graph.py`
    - `Stop_codon_count.py`
    - `hbb_similarity_graph.png`
    - `human_chimp_hbb_alignment.png`

## Requirements

- Python 3
- requests (for fetching sequences from NCBI)
- matplotlib (only for graphs)

Install them:

    pip install requests matplotlib

## How to run

1. Download this repository.
2. Open `main_2.py`.
3. Put an accession number in `fetch_fasta`, for example `fetch_fasta("NM_000518.5", 51, 494)` for the human HBB CDS. Leave out the start and stop positions to get the full sequence.
4. Run `main_2.py`. An internet connection is needed for fetching.

To compare HBB across species, run `hbb_comparison.py`. It fetches the CDS of each species from NCBI, translates it, compares it with the human protein and saves the similarity graph.

For the other graphs, open the script inside `visualization/`, put an accession number in `fetch_fasta` and an output image name in `PngFilePath`, then run it.

## Example output

For the human HBB CDS (`NM_000518.5`, CDS location 51-494):

    accession:  NM_000518.5
    cds_location:  51-494
    Description: Homo sapiens hemoglobin subunit beta (HBB), mRNA
    Length: 444
    Base count: {'A': 88, 'T': 107, 'G': 136, 'C': 113, 'N': 0}
    GC content: 56.08 %
    protein: MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH

For the species comparison:

    percentage similarity of human and mouse hbb:  80.27
    percentage similarity of human and chimpanzee hbb:  100.00
    percentage similarity of human and zebrafish hbb:  49.66
    percentage similarity of human and chicken hbb:  69.39

## Notes

- Translation assumes the input sequence is a CDS starting from the first base in reading frame 1.
- Stop codon counting counts all occurrences in reading frame 1 of the given sequence. For a full chromosome this includes occurrences outside genes, not only the actual stop codons at the end of genes.
- NCBI returns mRNA sequences written with `T` instead of `U`, so the sequence is converted to RNA before translation.
- Similarity is calculated by comparing amino acids position by position, without alignment. This works here because the HBB protein is 147 amino acids long in all the species compared.