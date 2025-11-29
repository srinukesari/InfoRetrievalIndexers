from Parser import ReutersParser
import json
import re
from tqdm import tqdm
import time
from query_processor import QueryProcessor

class NaiveIndexer:
    def __init__(self, smg_dir):
        self.filepaths = smg_dir
        self.tokens = [] # list of (docID, text) tuples
        self.F = [] # list of (term, docID) pairs in sorted order
        self.F_unique = [] # list of unique (term, docID) pairs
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
    
    def sort_with_tqdm(self):
        chunk_size = 100000  # adjust depending on your data size
        chunks = [self.F[i:i + chunk_size] for i in range(0, len(self.F), chunk_size)]

        # Sort each chunk with progress bar
        for chunk in tqdm(chunks, desc="Sorting chunks of term doc pairs: "):
            chunk.sort(key=lambda x: (x[0], x[1]))

        # Merge all sorted chunks together
        self.F = sorted([item for chunk in tqdm(chunks, desc = "merging chunks: ") for item in chunk], key=lambda x: (x[0], x[1]))

    def get_sorted_term_doc_pairs(self):
        #step1: term-docID pairs to list F
        for docid, text in tqdm(self.tokens,desc="Creating term doc pairs: "):
            for word in self.tokenize(text):
                if word.strip():
                    self.F.append((word, docid))

        self.sort_with_tqdm()
        #step2: sort list F by term and docID
        # tqdm.write("Sorting started...")
        # self.F.sort(key=lambda x: (x[0], x[1]))
        # tqdm.write("Sorting completed...")

        

    def get_unique_term_doc_pairs(self):
        #step3: remove duplicates
        prev_pair = None
        for pair in tqdm(self.F, desc="remove duplicates in term doc pairs: "):
            if pair != prev_pair:
                self.F_unique.append(pair)
                prev_pair = pair

    def create_index(self):
        #step4: create inverted index
        for term,docid in tqdm(self.F_unique, desc="Creating inverted index: "):
            if term in self.index:
                self.index[term].append(docid)
            else:
                self.index[term] = [docid]
    
    def search_term(self, term):
        return self.index.get(term.lower(), [])
    
    def search_and_query(self, terms):
        if not terms:
            return []
        
        result = self.search_term(terms[0])
        for term in terms[1:]:
            term_postings = self.search_term(term)
            if not term_postings:
                return []
            i = j = 0
            out = []
            while i < len(result) and j < len(term_postings):
                if result[i] == term_postings[j]:
                    out.append(result[i])
                    i += 1
                    j += 1
                elif result[i] < term_postings[j]:
                    i += 1
                else:
                    j += 1
            if not out:
                return []
            result = out
        return result
    
    def save_naive_index(self):
        with open("./Results/naive_index.json", "w", encoding="utf-8") as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)

    def show_stats(self):
        print(f"Total documents parsed: {len(self.tokens)}")
        print(f"Total term-docID pairs (with duplicates): {len(self.F)}")
        print(f"Total unique term-docID pairs: {len(self.F_unique)}")
        print(f"Total unique terms in index: {len(self.index)}")

        print("total sum of postings list lengths: ", sum(len(postings) for postings in self.index.values()))

        return {
            'total_documents': len(self.tokens),
            'total_term_doc_pairs': len(self.F),
            'total_unique_terms': len(self.index),
        }
    def build(self):
        print("Starting Naive Indexer...")
        naive_start_time = time.time()
        self.parse()
        self.get_sorted_term_doc_pairs()
        self.get_unique_term_doc_pairs()
        self.create_index()
        self.save_naive_index()
        self.show_stats()
        return time.time() - naive_start_time
    
    def test_sample_queries(self):
        # single_terms = ["zoran","zip","codes","fine"]
        single_terms = ["copper", "Chrysler", "Bundesbank","pineapple"]
        multiple_terms = [  ["Chrysler","Bundesbank"],
                            ["zoran","zip","yes"],
                           ["hero","codes"], 
                           ["yes","zip","ready"]]

        qp = QueryProcessor("./Results/naive_index.json")

        print("Single term queries:")
        qp.validate_queries(single_terms, "single")

        print("\nMultiple term (AND) queries:")
        qp.validate_queries(multiple_terms, "multiple")


if __name__ == "__main__":
    #test the naive indexer work flow
    naive_indexer = NaiveIndexer("Reuters21578")
    time = naive_indexer.build()
    print("Indexing completed and saved to naive_index.json")
    print(f"Naive Indexing time: {time:.2f} seconds")

    #test sample queries
    naive_indexer.test_sample_queries()