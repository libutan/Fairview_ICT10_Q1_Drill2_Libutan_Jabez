from pyscript import display, document

# Set label text for each <p> tag
display("Name here:", target="name")
display("Age here:", target="age")
display("School here:", target="school")

def generating_info(event=None):
    name = str(document.getElementById("input1").value)
    age = str(document.getElementById("input2").value)
    school = str(document.getElementById("input3").value)

    info = f"Name: {name}\nAge: {age}\nSchool: {school}"
    notes = f"{name} enjoys\t studying math, and coding\t on ICT, because it is fun."

    display(info, target="output1")
    display(notes, target="output2")
 