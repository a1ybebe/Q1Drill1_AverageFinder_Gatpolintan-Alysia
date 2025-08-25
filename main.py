from pyscript import document

def AverageTwo(event):

    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)

    if num1 == "" or num2 == "":
        document.getElementById("result").innerText = "⚠️ Please enter both scores."
        return

    num1 = float(num1)
    num2 = float(num2)

    average = (num1 + num2) / 2

    if average >= 75:
        status = "PASSED"
    else:
        status = "FAILED"

    document.getElementById("result").innerText = f"Average: {average:.1f}\nResult: {status}" 