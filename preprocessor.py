import re
import nltk
from bs4 import BeautifulSoup
import contractions

from nltk.corpus import stopwords, wordnet
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

class RobustIMDBPreprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        # Keep negations for sentiment
        self.negations = {"no", "not", "nor", "never"}
        self.stop_words = self.stop_words - self.negations
        # Add movie-specific neutral words to ignore
        self.stop_words.update({'movie', 'film'})
        
        self.lemmatizer = WordNetLemmatizer()

    def remove_html(self, text):
        return BeautifulSoup(text, "html.parser").get_text()

    def expand_contractions(self, text):
        return contractions.fix(text)

    def clean_text(self, text):
        # Remove HTML
        text = self.remove_html(text)
        # Expand contractions
        text = self.expand_contractions(text)
        # Lowercase
        text = text.lower()
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        # Remove non-alphabetic chars but keep spaces
        text = re.sub(r'[^a-z\s]', ' ', text)
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def get_wordnet_pos(self, treebank_tag):
        """Convert Treebank POS tags to WordNet POS tags for lemmatization"""
        if treebank_tag.startswith('J'):
            return wordnet.ADJ
        elif treebank_tag.startswith('V'):
            return wordnet.VERB
        elif treebank_tag.startswith('N'):
            return wordnet.NOUN
        elif treebank_tag.startswith('R'):
            return wordnet.ADV
        else:
            return wordnet.NOUN  # default to noun

    def preprocess(self, text):
        if not isinstance(text, str):
            return ""
        
        # 1. Clean text
        text = self.clean_text(text)
        
        # 2. Tokenize
        tokens = word_tokenize(text)
        
        # 3. POS tagging
        pos_tags = nltk.pos_tag(tokens)
        
        # 4. Lemmatize & remove stopwords (keep negations!)
        lemmas = []
        for token, pos in pos_tags:
            if token in self.stop_words or len(token) <= 1:
                continue
            wn_pos = self.get_wordnet_pos(pos)
            lemma = self.lemmatizer.lemmatize(token, wn_pos)
            lemmas.append(lemma)
        
        return " ".join(lemmas)

# Initialize preprocessor
preprocessor = RobustIMDBPreprocessor()