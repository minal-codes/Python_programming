f = open("poem.txt")
content = f.read()
if("twinkle" in content):
    print("Twinkle is present")
else:
    print("twinkle is not present")
f.close