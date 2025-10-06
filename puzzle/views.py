from django.shortcuts import render
from django.http import HttpResponse
from .forms import PuzzleForm
import math, random

VOWELS = set("aeiouAEIOU")

def to_binary(s: str) -> str:
    return " ".join(format(ord(c), "08b") for c in s)

def vowel_count(s: str) -> int:
    return sum(1 for c in s if c in VOWELS)

def treasure_hunt_simulation(limit_low=1, limit_high=100, max_attempts=5):
    secret = random.randint(limit_low, limit_high)
    low, high = limit_low, limit_high
    attempts = []
    for i in range(1, max_attempts + 1):
        guess = (low + high) // 2
        if guess > secret:
            attempts.append((i, guess, "Too high!"))
            high = guess - 1
        elif guess < secret:
            attempts.append((i, guess, "Too low!"))
            low = guess + 1
        else:
            attempts.append((i, guess, "Correct!"))
            return {"secret": secret, "attempts": attempts, "win": True}
    return {"secret": secret, "attempts": attempts, "win": False}

def home(request):
    context = {"form": PuzzleForm()}
    if request.method == "POST":
        form = PuzzleForm(request.POST)
        if form.is_valid():
            n = form.cleaned_data["number"]
            t = form.cleaned_data["text"]

            parity = "even" if n % 2 == 0 else "odd"
            number_result = {
                "n": n,
                "parity": parity,
                "value": math.sqrt(n) if parity == "even" else n ** 3,
                "label": "square root" if parity == "even" else "cube"
            }

            text_result = {
                "binary": to_binary(t),
                "vowels": vowel_count(t),
                "raw": t
            }

            hunt = treasure_hunt_simulation()

            context.update({
                "form": form,
                "number_result": number_result,
                "text_result": text_result,
                "hunt": hunt,
                "submitted": True
            })
        else:
            context["form"] = form
    return render(request, "puzzle/home.html", context)

def health(request):
    return HttpResponse("OK")

