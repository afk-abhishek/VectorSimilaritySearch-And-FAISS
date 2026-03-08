# Traditional Similarity Methods

Before the era of Deep Learning, 3 traditional methods were in use for similarity search:

## Jaccard Similarity

Jaccard similarity is a simple, but sometimes powerful similarity metric.

Given two sequences, A and B — we find the number of shared elements between both and divide this by the total number of elements from both sequences.

**Formula:**
```
Jaccard(A, B) = |A ∩ B| / |A ∪ B|
```

Where:
- `|A ∩ B|` = number of shared elements
- `|A ∪ B|` = total number of unique elements

## W-Shingling

Another similar technique is w-shingling. W-shingling uses the exact same logic of intersection / union — but with 'shingles'.

Instead of comparing individual words, w-shingling creates overlapping sequences of w consecutive words (n-grams) and then applies Jaccard similarity to these shingles.

**Example:**
```
Text: "the cat sat"
2-grams: {"the cat", "cat sat"}
```

## Levenshtein Distance

Another popular metric for comparing two strings is the Levenshtein distance. It is calculated as the number of operations required to change one string into another.

<p align="center">
  <img src="lev.webp" alt="Levenshtein Distance Formula" width="600"/>
</p>

The variables `a` and `b` represent our two strings, `i` and `j` represent the character position in `a` and `b` respectively.

**Operations:**
- Insertion
- Deletion
- Substitution

---

*Note: Considering sentences/documents as variables: 'a', 'b', 'c'...*