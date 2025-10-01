import json
import os
import re

from markov import *

def train_dir(model, dir_path):
    """ディレクトリ内のテキストファイルを学習する"""
    """ディレクトリ内のファイルを再起的に取得"""
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if not file.endswith(".md"):
                continue
            print("read:", file)
            file_path = os.path.join(root, file)
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
                # 不要な記号を削除する
                text = re.sub(r"(</+?>|&[a-z]+;|\{.+?\})", "", text)
                text = re.sub(r"[\(\) |()「」\u3000]", "", text)
                text = text.replace("&mdash;", "")

                train(model, text)

if __name__ == "__main__":
    MODEL_FILE = "markov_model_kinoko.json"

    if os.path.exists(MODEL_FILE):
        with open(MODEL_FILE, "r", encoding="utf-8") as f:
            model = json.load(f)
    else:
        model = {}
        ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
        SRC_DIR = os.path.join(ROOT_DIR, "kinokobooks", "src")
        train_dir(model, SRC_DIR)
        with open(MODEL_FILE, "w", encoding="utf-8") as f:
            json.dump(model, f, ensure_ascii=False, indent=4)

    for _ in range(3):
        print("-", generate(model))
