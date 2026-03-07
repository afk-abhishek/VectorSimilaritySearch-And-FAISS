#Before the era of Deep Learning, 3 traditional methods were in use for similarity search -->

##Jaccard Similarity:
Jaccard similarity is a simple, but sometimes powerful similarity metric.
Given two sequences, A and B — we find the number of shared elements between both and divide this by the total number 
of elements from both sequences.

##W-Shingling:
Another similar technique is w-shingling. w-shingling uses the exact same logic of intersection / union — but with ‘shingles’.

##Levenshtein Distance:
Another popular metric for comparing two strings is the Levenshtein distance. It is calculated as the number of operations 
required to change one string into another — and it’s calculated with-
<p align="center">
  <img src="lev.webp" alt="FAISS Logo" width="600"/>
</p>
The variables a and b represent our two strings, i and j represent the character position in a and b respectively.


(Considering sentences/documents as variables: 'a','b','c'...)