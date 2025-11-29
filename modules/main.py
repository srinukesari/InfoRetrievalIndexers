from Naive_indexer import NaiveIndexer
from SPIMI_indexer import SPIMIIndexer

Dir = "Reuters21578"

def main():
    #test the naive indexer work flow
    naive_indexer = NaiveIndexer(Dir)
    naive_time = naive_indexer.build()
    naive_indexer.test_sample_queries() 

    print("\n" + "="*50 + "\n")

    #test the SPIMI indexer work flow
    spimi_indexer = SPIMIIndexer(Dir)
    spimi_time = spimi_indexer.build()
    spimi_indexer.test_sample_queries()

    print("\n" + "="*50 + "\n")

    print(f"Indexing Summary:\nNaive Indexing time: {naive_time:.2f} seconds\nSPIMI Indexing time: {spimi_time:.2f} seconds")

if __name__ ==  "__main__":
    main()
    
    