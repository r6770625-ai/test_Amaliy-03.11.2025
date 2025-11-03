def letters_only(text):
    
    natija = ""
    for belgi in text:
        if belgi.isalpha():  
            natija += belgi
    return natija

print(letters_only("R!=:~0o0./c&}9k`60=y"))

print(letters_only("^,]%4B|@56a![0{2m>b1&4i4"))

print(letters_only("^U)6$22>8p)."))
