# DNA RNA Analyzer

A simple Python program that reads a FASTA file, analyzes the DNA sequence and saves a base composition graph.

## What it does

- Checks if the FASTA file is valid
- Shows header and sequence length
- Shows base count and base percentage
- Saves a base composition bar graph as PNG
- Shows GC content
- Shows reverse complement
- Converts DNA to RNA
- Shows codons

## Requirements

- Python 3
- matplotlib

Install matplotlib:

    pip install matplotlib

## How to Run

1. Download this repository.
2. Open `main_2.py`.
3. Replace `FastaFilePath` with your FASTA file path.
4. Replace `pngFilePath` with the name for your graph, for example `graph.png`.
5. Run `main_2.py`.

## Files

- `main_2.py` : main program
- `tools_dna/` : functions used by the program
- `Samples/` : sample files
- `Visualisation/` : Graphs