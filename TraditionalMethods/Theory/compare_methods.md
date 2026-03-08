# Comparison of Traditional Similarity Methods

This document demonstrates the differences between Jaccard similarity, w-shingling, and Levenshtein distance.

## Method Comparison

| METHOD | BEST FOR | LIMITATIONS |
|--------|----------|-------------|
| **Jaccard** | • Duplicate detection<br>• Document comparison<br>• Set similarity | • Ignores word order<br>• Ignores semantics<br>• Sensitive to doc length |
| **W-Shingling** | • Order-sensitive similarity<br>• Plagiarism detection<br>• Near-duplicate detection | • Still ignores semantics<br>• Window size tuning needed<br>• Higher computation |
| **Levenshtein** | • Spell checking<br>• Typo detection<br>• DNA sequence alignment<br>• Short string comparison | • Character-level only<br>• Expensive for long texts<br>• Not semantic<br>• O(n*m) complexity |

## Modern Solution

Use **vector embeddings** (Word2Vec, BERT, etc.) for semantic similarity! 
