from janome.tokenizer import Tokenizer
t = Tokenizer()

def divide(s):
    tokens = list(t.tokenize(s, wakati = True))
    return tokens