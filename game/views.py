import random
from django.shortcuts import render

def guess_number(request):
    message = ""
    number = request.session.get("number", random.randint(1, 10))
    request.session["number"] = number

    if request.method == "POST":
        try:
            guess = int(request.POST.get("guess"))
            if guess == number:
                message = f"🎉 Correct! The number was {number}. A new number has been generated."
                request.session["number"] = random.randint(1, 10)
            elif guess < number:
                message = "Too low! Try again."
            else:
                message = "Too high! Try again."
        except:
            message = "Please enter a valid number."

    return render(request, "game/guess.html", {"message": message})
