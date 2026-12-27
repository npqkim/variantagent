import random

BASES = "ACGT"
READ_LENGTH = 150
STEP_SIZE = 50

def mutate(gene, positions):
    """Mutate a gene at the given positions."""
    gene_list = list(gene)
    changes = []
    for pos in positions:
        original = gene_list[pos]
        # Swap the letter at the position with a random letter from the alphabet
        new_letter = random.choice(BASES.replace(original, ''))
        gene_list[pos] = new_letter
        changes.append((pos, original, new_letter))
    return ''.join(gene_list), changes


def cut_reads(mutated_gene, read_length=READ_LENGTH, step_size=STEP_SIZE):
    """Cut the mutated gene into reads of a fixed length."""
    reads = []
    for start in range(0, len(mutated_gene) - read_length + 1, step_size):
        read = mutated_gene[start:start + read_length]
        reads.append((start, read))
    return reads

if __name__ == "__main__":
    print(mutate("GATTACA", [1, 4]))
    print(cut_reads("GATTACA", 4, 2))