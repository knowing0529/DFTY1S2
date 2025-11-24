message = input("Enter a string: ").strip()

words = message.split()

acyronym = "" 

for word in words:
    acyronym += word[0].upper()

print("The acronym for '{}''is '{}'".format(message.strip(),acyronym))