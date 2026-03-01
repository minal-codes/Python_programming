letter = '''Dear <|Name|>,
You are selected!
<|Date|>'''

print(letter.repllace("<|Name|>", "Minal").replace("<|Date|>", "24 september 2026"))