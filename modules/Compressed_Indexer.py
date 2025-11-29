from Naive_indexer import NaiveIndexer
from Compressed_Dict import CompressionDict
from tqdm import tqdm

class CompressedIndexer:
    def __init__(self, indexer, compression_type="unfiltered"):
        self.original_indexer = indexer
        self.compression_type = compression_type
        self.compression = CompressionDict()
        self.postings_list = {}
        self.vocabulary_stats = {}
        self.compressed_index_obj = {}
        
        self.apply_compression()
    
    def apply_compression(self):        
        original_pairs = []
        for term, doc_ids in self.original_indexer.index.items():
            for doc_id in doc_ids:
                original_pairs.append((term, doc_id))

        
        compressed_pairs = []
        for term, doc_id in tqdm(original_pairs, desc=f"Applying {self.compression_type} compression: "):
            compressed_terms = self.compress_term(term)
            for compressed_term in compressed_terms:
                if compressed_term:
                    compressed_pairs.append((compressed_term, doc_id))
        
        for term, doc_id in tqdm(compressed_pairs, desc="Building compressed postings list: "):
            if term not in self.postings_list:
                self.postings_list[term] = []
            if doc_id not in self.postings_list[term]:
                self.postings_list[term].append(doc_id)
        
        for term in tqdm(self.postings_list, desc="Sorting postings lists: "):
            self.postings_list[term].sort(key=int)
    
    def compress_term(self, term):
        tokens = [term]
        
        if self.compression_type == "no_numbers":
            tokens = self.compression.apply_no_numbers(tokens)
        elif self.compression_type == "case_folding":
            tokens = self.compression.apply_case_folding(tokens)
        elif self.compression_type == "stop_words_30":
            tokens = self.compression.apply_stop_words_30(tokens)
        elif self.compression_type == "stop_words_150":
            tokens = self.compression.apply_stop_words_150(tokens)
        elif self.compression_type == "stemming":
            tokens = self.compression.apply_stemming(tokens)
        elif self.compression_type == "all":
            tokens = self.compression.apply_no_numbers(tokens)
            tokens = self.compression.apply_case_folding(tokens)
            tokens = self.compression.apply_stop_words_150(tokens)
            tokens = self.compression.apply_stemming(tokens)
        return tokens
    
    def get_statistics(self):
        distinct_terms = len(self.postings_list)
        
        total_postings = 0
        
        for postings in self.postings_list.values():
            total_postings += len(postings)
        
        return {
            'distinct_terms': distinct_terms,
            'total_postings': total_postings
        }
    
    def search_term(self, term):
        compressed_terms = self.compress_term(term.lower().strip())
        if compressed_terms and compressed_terms[0]:
            return self.postings_list.get(compressed_terms[0], [])
        return []
    
    def search_and_query(self, terms):
        if not terms:
            return []
        
        result = self.search_term(terms[0])
        for term in terms[1:]:
            term_postings = self.search_term(term)
            result = self.intersect_postings(result, term_postings)
            if not result:
                break
        return result
    
    def intersect_postings(self, list1, list2):
        result = []
        i, j = 0, 0
        
        while i < len(list1) and j < len(list2):
            if int(list1[i]) == int(list2[j]):
                result.append(list1[i])
                i += 1
                j += 1
            elif int(list1[i]) < int(list2[j]):
                i += 1
            else:
                j += 1
        
        return result

def generate_compression_table(naive_indexer):
    print("DICTIONARY COMPRESSION TABLE (Reuters-21578)")
    
    compression_types = [
        "unfiltered",
        "no_numbers", 
        "case_folding",
        "stop_words_30",
        "stop_words_150",
        "stemming",
        "all"
    ]
    
    results = {}
    
    unfiltered_stats = naive_indexer.show_stats()
    baseline = {
        'distinct_terms': unfiltered_stats['total_unique_terms'],
        'total_postings': unfiltered_stats['total_term_doc_pairs'],
    }
    
    results['unfiltered'] = baseline
    compressed_index_obj = {}
    
    # Apply each compression technique
    for compression_type in compression_types[1:]:
        print(f"Processing {compression_type}")
        compressed_indexer = CompressedIndexer(naive_indexer, compression_type)
        results[compression_type] = compressed_indexer.get_statistics()
        compressed_index_obj[compression_type] = compressed_indexer
    
    # Print table
    print(f"{'Technique':<15} {'Terms':<12} {'Postings':<12}")
    
    for technique in compression_types:
        stats = results[technique]
        print(f"{technique:<15} {stats['distinct_terms']:<12} {stats['total_postings']:<12}")
    
    return results, compressed_index_obj

def compare_query_results(naive_indexer, compression_results, CompressedIndexerObj):
    print("QUERY RESULTS COMPARISON")
    
    # Test queries from Subproject II
    test_queries = {
        'single': ["cinema", "power", "Zoran"],
        'and': [
            ["Zip", "Codes", "hero"],
            ["silver", "copper"], 
            ["sky", "bike", "oil"]
        ]
    }
    
    compression_types = ["no_numbers", "case_folding", "stop_words_30", "stop_words_150", "stemming"]
    
    print("\nSINGLE TERM QUERIES:")
    
    for query in test_queries['single']:
        print(f"\nQuery: '{query}'")
        original_results = naive_indexer.search_term(query)
        print(f"  Original: {len(original_results)} documents")
        
        for compression_type in compression_types:
            compressed_indexer = CompressedIndexerObj[compression_type]
            compressed_results = compressed_indexer.search_term(query)
            print(f"  {compression_type}: {len(compressed_results)} documents")
    
    print("\nAND QUERIES:")
    
    for query_terms in test_queries['and']:
        query_str = " AND ".join(query_terms)
        print(f"\nQuery: '{query_str}'")
        original_results = naive_indexer.search_and_query(query_terms)
        print(f"  Original: {len(original_results)} documents")
        
        for compression_type in compression_types:
            compressed_indexer = CompressedIndexerObj[compression_type]            
            compressed_results = compressed_indexer.search_and_query(query_terms)
            print(f"  {compression_type}: {len(compressed_results)} documents")

if __name__ == "__main__":
    naive_indexer = NaiveIndexer("Reuters21578")
    time = naive_indexer.build()

    compression_results, CompressedIndexerObj = generate_compression_table(naive_indexer)
    compare_query_results(naive_indexer, compression_results, CompressedIndexerObj)