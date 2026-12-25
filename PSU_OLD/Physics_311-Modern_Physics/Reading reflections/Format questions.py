startext = input()
text = startext.splitlines()
textbuffer = ""
for line in text:
    if line[0].isnumeric():
        if textbuffer != "":
            print(textbuffer + " \} \n blah \n")
        textbuffer = ""
        line = line[3:]
        textbuffer = textbuffer + "\\item \\emph\{ " + line
    else:
        textbuffer = textbuffer + line
        
print(textbuffer + " \}")