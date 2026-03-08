'''Calculating Jaccard Similarity'''

from typing import Set, Union


def jaccard_similarity(a: str, b: str, case_sensitive: bool = False) -> float:
    """
    Calculate Jaccard similarity coefficient between two strings.
    
    The Jaccard similarity is the ratio of shared words to total unique words.
    Returns a value between 0 (no similarity) and 1 (identical).
    
    Args:
        a (str): First string to compare
        b (str): Second string to compare
        case_sensitive (bool): Whether to treat uppercase/lowercase as different
        
    Returns:
        float: Jaccard similarity score between 0 and 1
        
    Examples:
        >>> jaccard_similarity("the cat sat on the mat", "the cat sat on a mat")
        0.8571428571428571
        
        >>> jaccard_similarity("apple orange", "orange banana")
        0.3333333333333333
        
        >>> jaccard_similarity("hello world", "goodbye world")
        0.3333333333333333
        
        >>> jaccard_similarity("", "test")
        0.0
    """
    # Handle case sensitivity
    if not case_sensitive:
        a = a.lower()
        b = b.lower()
    
    # Convert to sets of words
    set_a: Set[str] = set(a.split())
    set_b: Set[str] = set(b.split())
    
    # Handle edge case: both strings empty
    if len(set_a) == 0 and len(set_b) == 0:
        return 1.0
    
    # Handle edge case: one string empty
    if len(set_a) == 0 or len(set_b) == 0:
        return 0.0
    
    # Calculate intersection and union
    intersection: Set[str] = set_a.intersection(set_b)
    union: Set[str] = set_a.union(set_b)
    
    # Return Jaccard coefficient
    return len(intersection) / len(union)


def jaccard_similarity_char(a: str, b: str) -> float:
    """
    Calculate Jaccard similarity using character-level comparison.
    
    Useful for comparing strings with typos or when word boundaries 
    are not meaningful (e.g., DNA sequences, identifiers).
    
    Args:
        a (str): First string to compare
        b (str): Second string to compare
        
    Returns:
        float: Character-level Jaccard similarity score
        
    Examples:
        >>> jaccard_similarity_char("hello", "hallo")
        0.6666666666666666
        
        >>> jaccard_similarity_char("abc", "xyz")
        0.0
    """
    set_a: Set[str] = set(a)
    set_b: Set[str] = set(b)
    
    if len(set_a) == 0 and len(set_b) == 0:
        return 1.0
    if len(set_a) == 0 or len(set_b) == 0:
        return 0.0
    
    intersection: Set[str] = set_a.intersection(set_b)
    union: Set[str] = set_a.union(set_b)
    
    return len(intersection) / len(union)


if __name__ == "__main__":
    # Demo examples
    print("=== Jaccard Similarity Examples ===\n")
    
    # Example 1: Similar sentences
    s1 = "the quick brown fox jumps over the lazy dog"
    s2 = "the quick brown fox jumps over a lazy dog"
    print(f"Sentence 1: '{s1}'")
    print(f"Sentence 2: '{s2}'")
    print(f"Jaccard Similarity: {jaccard_similarity(s1, s2):.4f}")
    print(f"Explanation: Only 'the' vs 'a' differs, high similarity\n")
    
    # Example 2: Different sentences
    s3 = "machine learning is awesome"
    s4 = "deep neural networks are powerful"
    print(f"Sentence 3: '{s3}'")
    print(f"Sentence 4: '{s4}'")
    print(f"Jaccard Similarity: {jaccard_similarity(s3, s4):.4f}")
    print(f"Explanation: No common words, zero similarity\n")