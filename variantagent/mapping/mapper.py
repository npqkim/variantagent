from index.fm_index import FMIndex
from mapping.fasta import read_fasta


def map_read(file_path, read):
    """Return every position where read exactly matches the reference."""
    reference = read_fasta(file_path)
    return FMIndex(reference).locate(read)


if __name__ == "__main__":
    print(map_read("tests/tiny.fasta", "ATA"))