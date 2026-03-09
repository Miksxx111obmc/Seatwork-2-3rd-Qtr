from pyscript import document

def signup(e=None):

    reg = document.getElementById("regstat").value
    med = document.getElementById("medstat").value
    grade = int(document.getElementById("gradelvl").value)
    sec = document.getElementById("secname").value

    result = document.getElementById("resultmsg")

    if reg == "no":
        result.innerHTML = "Not eligible. Please complete the online registration."
        return

    if med == "no":
        result.innerHTML = "Not eligible. Please secure medical clearance."
        return

    if (grade == 7 and sec == "e") or (grade == 10 and sec == "e") or (grade == 12 and sec == "a"):
        team = "Green Hornets"

    elif (grade == 7 and sec == "r") or (grade == 10 and sec == "r") or (grade == 12 and sec == "t"):
        team = "Yellow Tigers"

    elif (grade == 8 and sec == "e") or (grade == 9 and sec == "e") or (grade == 11 and sec == "a"):
        team = "Red Bulldogs"

    elif (grade == 8 and sec == "r") or (grade == 9 and sec == "r") or (grade == 11 and sec == "t"):
        team = "Blue Bears"


    result.innerHTML = "Congratulations! You are part of the " + team + "!"