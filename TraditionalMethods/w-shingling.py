'''Calculating w-shingling Similarity, almost similar to Jaccard but
uses n-grams'''

def similarity(a:str,b:str):

    #convert to individual sets
    x=set(a.split())
    y=set(b.split())
    
    union=x.union(y)
    shared=x.intersection(y)

    return len(shared)/len(union)

#using 2-grams
s=input().split()
result=set([' '.join([s[i],s[i+1]]) for i in range(len(s)-1)])

#call=similarity(s1,s2)