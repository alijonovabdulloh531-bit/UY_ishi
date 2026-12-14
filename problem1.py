def count_vowels_and_consonants(text:str)-> dict:
    text=text.lower()
    return{
        "Unli": sum(1 for i in text if i in "aeiou"),
        "Undosh": sum(1 for i in text if i.isalpha() and i not in "aeiou")
    }


print(count_vowels_and_consonants("Salom Dunyo!"))