'''Calculating Jaccard Similarity'''

def Jaccard(a:str,b:str):

    #convert to individual sets
    x=set(a.split())
    y=set(b.split())
    
    union=x.union(y)
    shared=x.intersection(y)

    return len(shared)/len(union)