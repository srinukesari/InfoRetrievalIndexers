import json
class QueryProcessor:
    def __init__(self, index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            self.idx = json.load(f)

    def postings(self, term):
        return self.idx.get(term.lower(), [])
    
    def and_query(self, terms):
        # normalize
        terms = [t.lower() for t in terms if t.strip()]
        if not terms:
            return []

        #get postings and exit if found any empty
        lists = [self.postings(term) for term in terms]
        for L in lists:
            if not L:
                return []
        
        #intersect
        lists.sort(key=len)
        acc = lists[0]
        for L in lists[1:]:
            i = j = 0
            out = []
            while i < len(acc) and j < len(L):
                if acc[i] == L[j]:
                    out.append(acc[i]); i += 1; j += 1
                elif acc[i] < L[j]:
                    i += 1
                else:
                    j += 1
            if not out:
                return []
            acc = out
        return acc

    def validate_queries(self, queries, type):
        for query in queries:
            print("Processing query:", query, "type", type)
            if type.lower() == "single":
                docs = self.postings(query)
                print(f"{query} -> doc_count={len(docs)} docs={docs}")
            else:
                docs = self.and_query(query)
                print(f"{' AND '.join(query)} -> doc_count={len(docs)} docs={docs}")
        
    