with open('sample.txt', 'r') as file: 
    text = file.read()


text = text.replace('.', ' ') 
text = text.lower()
text = text.split()

# print(text)

counts = {}

for word in text: 
        if word in counts:
              counts[word] += 1
        else:
              counts[word] = 1  

sort = sorted(counts.items(), key=lambda x: x[1], reverse=True)
#how to format this in descending order only top 10 should be allowed 
for word, count in sort[:10]:
    print(f"{word}: {count}")


