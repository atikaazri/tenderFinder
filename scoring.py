from sentence_transformers import SentenceTransformer, util
import os
from vars import *

#please note that this is using a mini-lm model currently,
#it might not be the best, but it will work for now
#to get around this, don't use threshold, all tenders will be emailed, just sorted by score


# Global load — load model once
model = SentenceTransformer('all-MiniLM-L6-v2')


    
def clear_existing_file(path): #jic ran it 2 many times
    if os.path.isfile(path):
        os.remove(path)
        
def compute_score(title, pos_vec, neg_vec):
    title_vec = model.encode(title, convert_to_tensor=True)
    pos_sim = util.cos_sim(title_vec, pos_vec).item()
    neg_sim = util.cos_sim(title_vec, neg_vec).item()
    return pos_sim*1.7 - 0.3*neg_sim ###positive similarity is more important than negative 

def customize(df, positive_concepts, negative_concepts, xfilename):
    positive_concepts = list(set(map(str.lower, positive_concepts)))
    negative_concepts = list(set(map(str.lower, negative_concepts)))

    pos_vec = model.encode(positive_concepts, convert_to_tensor=True).mean(dim=0)
    neg_vec = model.encode(negative_concepts, convert_to_tensor=True).mean(dim=0)

    df["Score"] = df["Title"].apply(lambda x: compute_score(x, pos_vec, neg_vec))

    if xthresholdUse:
        df = df[df["Score"] >= xthresholdScore]
        print('filtering...')

    df_sorted = df.sort_values(by="Score", ascending=False)
    print(xfilename)
    output_file = os.path.join(DIROFALL, xfilename)
    clear_existing_file(output_file)
    df_sorted.to_csv(output_file, index=False)

    # print(f"Saved filtered/sorted file: {output_file}")

    return output_file