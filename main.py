from pyscript import document

def Average(event):
    
    #to find the average between the two scores and use the imputs given
    num1 = int(document.getElementById("num1").value)
    num2 = int(document.getElementById("num2").value)

    #to not go beyond 100 or below 0
    if (0 <= num1 <= 100 and 0 <= num2 <= 100):
            document.getElementById("result").innerText = "⚠️ Please enter numbers between 0 and 100."
            document.getElementById("passed").innerText = ""
    
    result = (num1 + num2) / 2
    document.getElementById("result").innerText = f"Average: {result}"

    if (result >= 75):
        document.getElementById("passed").innerText = "✅ Passed"
    
    else: 
        document.getElementById("passed").innerText = "❌ Failed"
