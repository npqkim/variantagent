from index.fm_index import FMIndex
from mapping.fasta import read_fasta

MAX_MISMATCH = 1

def map_read(read, fm_index):
    """Return every position where read exactly matches the reference."""
    return fm_index.locate(read)

def map_read_with_mismatch(reference, read, fm_index, k=MAX_MISMATCH):
    # split to n pieces
    pieces = []
    n = k + 1
    size = len(read) // n
    for i in range(n):
        start = i * size
        end = len(read) if i == n - 1 else start + size
        pieces.append((start, read[start:end]))

    # find possible places the read starts
    candidate_starts = set() # set, not list to skip duplicates
    for offset, piece in pieces:
        for hit in fm_index.locate(piece):
            start = hit - offset
            if start >= 0 and start + len(read) <= len(reference):
                candidate_starts.add(start)

    # limit to k mismatches
    matches = []
    for start in candidate_starts:
        window = reference[start:start + len(read)]
        mismatches = sum(a != b for a, b in zip(read, window)) # calc num spots letters differ
        if mismatches <= k:
            matches.append(start)
    return sorted(matches)

if __name__ == "__main__":
    reference = read_fasta("tests/tiny.fasta")
    fm_index = FMIndex(reference)

    print(map_read("ATTA", fm_index))                           # [1]
    print(map_read_with_mismatch(reference, "ATGA", fm_index))  # [1]

    print(map_read_with_mismatch(reference, "AGGA", fm_index))  # > k mismatches []
    print(map_read_with_mismatch(reference, "ATTA", fm_index))  # [1]