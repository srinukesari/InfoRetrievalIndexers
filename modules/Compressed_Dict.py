class CompressionDict:
    def __init__(self):
        # 30 stop words
        self.stop_words_30 = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by',
            'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did',
            'will', 'would', 'could', 'should'
        }
        
        # 150 stop words
        self.stop_words_150 = self.stop_words_30.union({
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your', 'yours',
            'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', 'her', 'hers',
            'herself', 'it', 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves',
            'what', 'which', 'who', 'whom', 'this', 'that', 'these', 'those', 'am', 'is', 'are',
            'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does',
            'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until',
            'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into',
            'through', 'during', 'before', 'after', 'above', 'below', 'up', 'down', 'out', 'off',
            'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where',
            'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some',
            'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very',
            's', 't', 'can', 'will', 'just', 'don', 'should', 'now', 'd', 'll', 'm', 'o', 're',
            've', 'y', 'ain', 'aren', 'couldn', 'didn', 'doesn', 'hadn', 'hasn', 'haven',
            'isn', 'ma', 'mightn', 'mustn', 'needn', 'shan', 'shouldn', 'wasn', 'weren', 'won', 'wouldn'
        })
    
    def apply_no_numbers(self, words):
        return [w for w in words if not w.isdigit()]
    
    def apply_case_folding(self, words):
        return [w.lower() for w in words]
    
    def apply_stop_words_30(self, words):
        return [w for w in words if w.lower() not in self.stop_words_30]
    
    def apply_stop_words_150(self, words):
        return [w for w in words if w.lower() not in self.stop_words_150]
    
    def apply_stemming(self, words):
        processed = []
        for w in words:
            stemmed = self.simple_stem(w)
            processed.append(stemmed)
        return processed
        
    def simple_stem(self, token):
        if len(token) <= 3:
            return token

        suffix_list = [
            'ing', 'ed', 'er', 'est', 'ly', 
            'tion', 'sion', 'ness', 'ment', 'able', 'ible'
        ]

        for suf in suffix_list:
            if token.endswith(suf) and len(token) > len(suf) + 2:
                return token[:-len(suf)]

        if token.endswith('s') and len(token) > 3 and not token.endswith('ss'):
            return token[:-1]

        return token
