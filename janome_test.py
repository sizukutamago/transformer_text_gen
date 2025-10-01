from janome.tokenizer import Tokenizer

sample_text = "今日は良い天気ですね。"

tokenizer = Tokenizer()
tokens = list(tokenizer.tokenize(sample_text))

surface_list = [token.surface for token in tokens]
print("|".join(surface_list))
print("--------------------------------")

for t in tokens:
    face = t.surface
    pos = t.part_of_speech
    base = t.base_form
    reading = t.reading
    phonetic = t.phonetic
    print(f"{face}\t{pos},{base},{reading},{phonetic}")