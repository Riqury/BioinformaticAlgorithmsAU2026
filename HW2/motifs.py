from fractions import Fraction


def _to_fraction(value: float) -> Fraction:
    return Fraction(value).limit_denominator(1000)


def _exact_probability(pattern: str, profile: dict[str, list[float]]) -> Fraction:
    prob = Fraction(1, 1)
    for i, ch in enumerate(pattern):
        prob *= _to_fraction(profile[ch][i])
    return prob


def _counts_profile(motifs: list[str]) -> list[dict[str, int]]:
    t = len(motifs)
    k = len(motifs[0]) if t > 0 else 0
    counts = []
    for i in range(k):
        c = {base: 1 for base in "ACGT"}
        for motif in motifs:
            c[motif[i]] += 1
        counts.append(c)
    return counts


def _most_probable_by_counts(text: str, k: int, counts: list[dict[str, int]]) -> str:
    best_kmer = text[:k]
    best_value = 1
    for i, ch in enumerate(best_kmer):
        best_value *= counts[i][ch]

    for start in range(1, len(text) - k + 1):
        kmer = text[start : start + k]
        value = 1
        for i, ch in enumerate(kmer):
            value *= counts[i][ch]
        if value > best_value:
            best_value = value
            best_kmer = kmer
    return best_kmer


def score(motifs: list[str]) -> int:
    if not motifs:
        return 0
    k = len(motifs[0])
    consensus = []
    for i in range(k):
        counts = {base: 0 for base in "ACGT"}
        for motif in motifs:
            counts[motif[i]] += 1
        consensus.append(max("ACGT", key=lambda b: counts[b]))
    consensus_str = "".join(consensus)

    mismatches = 0
    for motif in motifs:
        for i, ch in enumerate(motif):
            if ch != consensus_str[i]:
                mismatches += 1
    return mismatches


def profile_with_pseudocounts(
    motifs: list[str],
) -> dict[str, list[float]]:
    t = len(motifs)
    k = len(motifs[0]) if t > 0 else 0
    profile = {base: [0.0] * k for base in "ACGT"}
    denominator = t + 4

    for i in range(k):
        counts = {base: 1 for base in "ACGT"}
        for motif in motifs:
            counts[motif[i]] += 1
        for base in "ACGT":
            profile[base][i] = counts[base] / denominator

    return profile


def profile_probability(
    pattern: str,
    profile: dict[str, list[float]],
) -> float:
    return float(_exact_probability(pattern, profile))


def profile_most_probable_kmer(
    text: str,
    k: int,
    profile: dict[str, list[float]],
) -> str:
    best_kmer = text[:k]
    best_prob = _exact_probability(best_kmer, profile)

    for i in range(1, len(text) - k + 1):
        kmer = text[i : i + k]
        prob = _exact_probability(kmer, profile)
        if prob > best_prob:
            best_prob = prob
            best_kmer = kmer

    return best_kmer


def greedy_motif_search(dna: list[str], k: int) -> list[str]:
    t = len(dna)
    best_motifs = [seq[:k] for seq in dna]
    best_score = score(best_motifs)

    first_seq = dna[0]
    for i in range(len(first_seq) - k + 1):
        motifs = [first_seq[i : i + k]]
        for j in range(1, t):
            counts = _counts_profile(motifs)
            next_motif = _most_probable_by_counts(dna[j], k, counts)
            motifs.append(next_motif)

        current_score = score(motifs)
        if current_score < best_score:
            best_score = current_score
            best_motifs = motifs

    return best_motifs
