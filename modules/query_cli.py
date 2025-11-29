from query_processor import QueryProcessor
def main():
    #test the query processor work flow
    indexer = input("Options: \n1 for naive indexer, \n2 for SPIMI indexer \n3. for challenge queries \nEnter your choice: ")
    if indexer == "1":
        qp = QueryProcessor("./Results/naive_index.json")
    elif indexer == "2":
        qp = QueryProcessor("./Results/spimi_index.json")
    elif indexer == "3":
        challenge_query_results()
        return
    
    while True:
        choice = input("Options: \n1 for single term query, \n2 for AND query, \n 0 to exit: \n Enter your choice: ")
        if choice == "0":
            break
        elif choice == "1":
            term = input("Enter a single term: ").strip().lower()
            qp.validate_queries([term], "single")
        elif choice == "2":
            terms = input("Enter multiple terms separated by space: ").strip().lower().split()
            qp.validate_queries([terms], "and")
        else:
            print("Invalid choice. Please try again.\n\n")

def challenge_query_results():
    naive = QueryProcessor("./Results/naive_index.json")
    spimi = QueryProcessor("./Results/spimi_index.json")

    queries = [
        ["copper","single"],
        ["Chrysler","single"],
        ["Bundesbank","single"],
        ["pineapple","single"],
        [["Chrysler","Bundesbank"],"and"],
    ]
    print("Naive Indexer Results:")
    for query in queries:
        if query[1] == "single":
            naive.validate_queries([query[0]], "single")
        else:
            naive.validate_queries([query[0]], "and")
    print("\nSPIMI Indexer Results:")
    for query in queries:
        if query[1] == "single":
            spimi.validate_queries([query[0]], "single")
        else:
            spimi.validate_queries([query[0]], "and")
        
        
if __name__ == "__main__":
    main()
