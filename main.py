from pyscript import display, document # type: ignore
def getting_average(e=None):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)
    num3 = float(document.getElementById("input3").value)
    num4 = float(document.getElementById("input4").value)
    num5 = float(document.getElementById("input5").value)
    num6 = float(document.getElementById("input6").value)
    result = num1 + num2 + num3 + num4 + num5 + num6
    average_result = f"The average grade is: {result / 6:.2f}"

    display(average_result, target="profile_grades")