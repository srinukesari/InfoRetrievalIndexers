import os
import re
import json
import time
from tqdm import tqdm
from Parser import ReutersParser
from query_processor import QueryProcessor

class SPIMIIndexer:
    def __init__(self, smg_dir):
        self.filepaths = smg_dir
        self.tokens = [] # list of (docID, text) tuples
        self.index = {}
    
    def parse(self):
        parser = ReutersParser(self.filepaths)
        parser.parse_files()
        self.tokens = parser.get_documents()
    
    def tokenize(self, text):
        if not text:
            return []
        
        text = text.lower()
        text = re.sub(r'[\d]', ' ', text)
        text = re.sub(r'[^\w\s]', ' ', text)
        return text.split(" ")
    
    def create_inverted_index(self):
        #step1: term-docID pairs to list F
        for docid, text in tqdm(self.tokens,desc="Creating term doc pairs: "):
            for word in self.tokenize(text):
                if word.strip():
                    if word not in self.index:
                        self.index[word] = [docid]
                    elif self.index[word][-1] != docid:
                        self.index[word].append(docid)

    def save_spimi_index(self):
        with open("./Results/spimi_index.json", "w", encoding="utf-8") as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)

    def show_stats(self):
        print(f"Total documents parsed: {len(self.tokens)}")
        print(f"Total unique terms in SPIMI index: {len(self.index)}")
        print("total sum of postings:", sum(len(postings) for postings in self.index.values()))

    def build(self):
        print("Starting SPIMI Indexer...")
        spimi_start_time = time.time()
        self.parse()
        self.create_inverted_index()
        self.save_spimi_index()
        self.show_stats()
        return time.time() - spimi_start_time
    
    def test_sample_queries(self):
        # single_terms = ["zoran","zip","codes","fine"]
        single_terms = ["copper", "Chrysler", "Bundesbank","pineapple"]
        multiple_terms = [
                            ["Chrysler", "Bundesbank"],
                            ["zoran","zip","yes"],
                           ["hero","codes"], 
                           ["yes","zip","ready"],
                           ["nonexistent","term"]]

        qp = QueryProcessor("./Results/spimi_index.json")
        print("Single term queries:")
        qp.validate_queries(single_terms, "single")
        print("\nMultiple term (AND) queries:")
        qp.validate_queries(multiple_terms, "multiple")

if __name__ == "__main__":
    #test the naive indexer work flow
    spimi_indexer = SPIMIIndexer("Reuters21578")
    time = spimi_indexer.build()
    print("Indexing completed and saved to spimi_index.json")
    print(f"SPIMI Indexing time: {time:.2f} seconds")

    # test sample queries
    spimi_indexer.test_sample_queries()