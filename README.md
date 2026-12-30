# DNA RNA Analyzer

A Python program that reads a FASTA file and analyzes the DNA sequence using custom-built tools.

## What it does

- Fetches a sequence directly from NCBI using an accession number, with optional start and stop positions for CDS
- Parses the FASTA header into accession, CDS location (if present) and description
- Shows sequence length
- Shows base count and base percentage (A, T, G, C)
- Calculates GC content
- Generates the reverse complement
- Converts DNA to RNA
- Splits the sequence into codons
- Counts stop codons (TAA, TAG, TGA) in reading frame 1
- Translates a CDS into protein using a standard codon table
    - Stops translation at the first stop codon
    - Uses `X` for unknown codons such as `NNN`
- Saves colour-coded bar graphs using matplotlib
    - Base composition graph
    - Stop codon count graph

## Project structure

- `main_2.py` : main program
- `tools_dna/` : analysis functions, one tool per file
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
- `Samples/` : sample FASTA files
    - `Enterobacteria_phage.txt`
    - `HBB.txt`
    - `HBB_CDS_NM_000518.5.fasta`
    - `U49845_yeast.fasta`
- `visualization/` : graph scripts
    - `Base_Composition_graph.py`
    - `Stop_codon_count.py`

## Requirements

- Python 3
- matplotlib (only for graphs)

Install matplotlib:

    pip install matplotlib

## How to run

1. Download this repository.
2. Open `main_2.py`.
3. Replace `FastaFilePath` with the path of your FASTA file, for example `Samples/HBB_CDS_NM_000518.5.fasta`.
4. Run `main_2.py`.

For graphs, open the script inside `visualization/`, replace `FastaFilePath` with your file path and `PngFilePath` with the output image name, then run it.

## Example output

For the human HBB CDS (`NM_000518.5`, CDS location 51-494):

    accession:  NM_000518.5
    cds_location:  51-494
    Description: Homo sapiens hemoglobin subunit beta (HBB), mRNA
    Length: 444
    protein: MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH
    stop codon: 1

## Notes

- Translation assumes the input sequence is a CDS starting from the first base in reading frame 1.
- Stop codon counting counts all occurrences in reading frame 1 of the given sequence. For a full chromosome this includes occurrences outside genes, not only the actual stop codons at the end of genes.
