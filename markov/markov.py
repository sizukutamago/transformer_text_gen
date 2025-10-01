import json
import os
import random
from janome.tokenizer import Tokenizer

# initialize
HEAD = "<HEAD>"
tokenizer = Tokenizer()
model = {}

def train(model, text):
    """テキストを学習してモデルを生成する"""

    text = text.replace("。","。\n")
    sentences = text.split("\n")

    for sentence in sentences:
        sentence = sentence.strip()
        if sentence == "":
            continue

        # 形態素解析
        tokens = tokenizer.tokenize(sentence)
        
        words = [token.surface for token in tokens]

        # 3-gramを生成
        ngrams = []
        for i in range(len(words) - 2):
            ngram = (words[i], words[i+1], words[i+2])
            ngrams.append(ngram)

        # 3-gramをモデルに追加
        is_head = True
        for ngram in ngrams:
            if is_head:
                # 文頭は特別扱いとする
                key = f"{HEAD}:{ngram[0]}"
                add_model(model, key, ngram[1])
                is_head = False
            key = f"{ngram[0]}:{ngram[1]}"
            add_model(model, key, ngram[2])
            
def add_model(model, key, value):
    """辞書型のモデルに値を追加する"""
    if key not in model:
        model[key] = []
    if value not in model[key]:
        model[key].append(value)

def generate(model, start_word=None, max_length=100):
    """モデルから文章を生成する"""
    if start_word is None:
        head_keys = [key for key in model.keys() if key.startswith(HEAD)]

        start_word = random.choice(head_keys)
    else:
        start_word = f"{HEAD}:{start_word}"

    result = [start_word.split(":")[1]]
    current_word = start_word

    for _ in range(max_length):
        if current_word not in model:
            break

        next_word = random.choice(model[current_word])
        result.append(next_word)
        current_word = f"{current_word.split(':')[1]}:{next_word}"

    return "".join(result)

if __name__ == "__main__":
    MODEL_FILE = "model.json"

    if os.path.exists(MODEL_FILE):
        with open(MODEL_FILE, "r", encoding="utf-8") as f:
            model = json.load(f)
    else:
        model = {}
        with open("shinri_shiken_fix.txt", "r", encoding="utf-8") as f:
            train(model, f.read())
            with open(MODEL_FILE, "w", encoding="utf-8") as f:
                json.dump(model, f, ensure_ascii=False, indent=4)

    for _ in range(3):
        print("-", generate(model))
        