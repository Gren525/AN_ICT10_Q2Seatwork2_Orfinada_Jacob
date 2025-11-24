from pyscript import document

def operation(event):
    
    show = document.getElementById("gwabox").style
    show.display = "block"

    gwa = document.getElementById("gwa")
    gwa.innerHTML = ""

    try:
        sub1 = float(document.getElementById("num1").value)
        sub2 = float(document.getElementById("num2").value)
        sub3 = float(document.getElementById("num3").value)
        sub4 = float(document.getElementById("num4").value)
        sub5 = float(document.getElementById("num5").value)
        sub6 = float(document.getElementById("num6").value)
        level = int(document.getElementById("level").value)


        name = document.getElementById("name").value.strip()

        if name == "" or level == "":
            gwa.innerText = "Please enter all information correctly."
            return

    except Exception:
        gwa.innerText = "Please enter all information correctly."
        return

    calculate = (sub1 + sub2 + sub3 + sub4 + sub5 + sub6) / 6
    result = f"Greetings {name}! Your GWA is: {calculate:.2f} for grade level {level}."

    gwa.innerHTML = result
