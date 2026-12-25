def read_fasta(file_path):
    """
    Reads a FASTA file and returns a dictionary of sequences.
    
    Args:
        file_path (str): Path to the FASTA file.
    """
    sequences = {}
    header = None

    with open(file_path, "r") as fasta_file:
        for line in fasta_file:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                header = line[1:].strip()
                sequences[header] = ""
            elif header is not None:
                sequences[header] += line

    if not sequences:
        raise ValueError("No sequence was found.")

    return next(iter(sequences.values()), "").upper()


if __name__ == "__main__":
    print(read_fasta("/Users/kimnguyen/variantagent/variantagent/tests/tiny.fasta")) 