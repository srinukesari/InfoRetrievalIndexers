import os
import re
from tqdm import tqdm

REUTERS_RE_PATTERN = re.compile(
    r'<REUTERS\b(?P<attrs>[^>]*)>(?P<body>.*?)</REUTERS>',
    re.IGNORECASE | re.DOTALL
)

NEWID_RE = re.compile(r'\bNEWID\s*=\s*["\'](?P<NEWID>\d+)["\']', re.I)
TITLE_RE = re.compile(r'<TITLE>(?P<title>.*?)</TITLE>', re.I | re.DOTALL)
BODY_RE = re.compile(r'<BODY>(?P<body>.*?)</BODY>', re.I | re.DOTALL)

class ReutersParser:
    def __init__(self,root_path):
        self.path = root_path
        self.documents = [] # list of (docID, text) tuples
        self.doc_count = 0
    
    def parse_document(self, filename):
        filepath = os.path.join(self.path, filename)
        with open(filepath, 'r', encoding='latin-1', errors='ignore') as file:
            content = file.read()

        matches = REUTERS_RE_PATTERN.finditer(content)

        for match in matches:
            attrs = match.group('attrs')
            inner = match.group('body').strip()

            # Extract the NEWID attribute
            newid_match = NEWID_RE.search(attrs)
            if newid_match:
                doc_id = int(newid_match.group("NEWID"))
                tm = TITLE_RE.search(inner)
                bm = BODY_RE.search(inner)
                title = tm.group("title") if tm else ""
                body  = bm.group("body")  if bm else ""
                text  = (f"{title} {body}").strip() or inner.strip()
                self.documents.append((doc_id, text))
                self.doc_count += 1

    def parse_files(self):
        sgmfiles = [file for file in os.listdir(self.path) if file.endswith('.sgm')]

        for filename in tqdm(sgmfiles, desc="Parsing SGML files: "):
            self.parse_document(filename)

    def get_documents(self):
        return self.documents
    
if __name__ == "__main__":
    #test the parser work flow
    parser = ReutersParser("Reuters21578")
    parser.parse_files()
    docs = parser.get_documents()
    print(f"Total documents parsed: {len(docs)}")
    
    while True:
        choice = int(input("Get a sample document of your choice, enter a number between 1 and "f"{len(docs)} or enter 0 to exit:"))
        if choice == 0:
            break
        elif 1 <= choice <= len(docs):
            doc_id, text = docs[choice - 1]
            print(f"Document ID: {doc_id}\nContent:\n{text}\n")
        else:
            print("Invalid choice. Please try again.\n\n")