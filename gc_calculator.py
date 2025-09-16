from Bio import SeqIO
import argparse

def calculate_gc_content(sequence):
    """Calculates the GC content of a given sequence."""
    gc_count = sequence.upper().count('G') + sequence.upper().count('C')
    total_bases = len(sequence)
    if total_bases == 0:
        return 0
    return (gc_count / total_bases) * 100

def main():
    """Main function to parse arguments and process the FASTA file."""
    parser = argparse.ArgumentParser(description="Calculate GC content for sequences in a FASTA file.")
    parser.add_argument("fasta_file", help="Path to the input FASTA file.")
    args = parser.parse_args()

    try:
        with open(args.fasta_file, "r") as handle:
            for record in SeqIO.parse(handle, "fasta"):
                gc_percentage = calculate_gc_content(str(record.seq))
                print(f"Sequence ID: {record.id}")
                print(f"GC Content: {gc_percentage:.2f}%")
                print("-" * 20)
    except FileNotFoundError:
        print(f"Error: The file '{args.fasta_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()