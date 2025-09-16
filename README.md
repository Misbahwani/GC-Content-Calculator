# GC Content Calculator

A simple command-line tool written in Python to calculate the GC content for each sequence in a FASTA file.

## Features

-   Parses a FASTA file and iterates through each sequence record.
-   Calculates the percentage of Guanine (G) and Cytosine (C) bases.
-   Outputs the sequence ID and its corresponding GC content.
-   Handles potential errors like a missing file.

## Prerequisites

To run this script, you need to have Python and the `Biopython` library installed. You can install `Biopython` using pip:

```bash
pip install biopython