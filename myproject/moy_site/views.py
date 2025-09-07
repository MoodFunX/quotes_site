from django.shortcuts import render, redirect, get_object_or_404
import random
from .new_quotes import QuoteForm
from .models import Quote
# Create your views here.
from django.http import HttpResponse

def random_quote(request):
    quotes=Quote.objects.all()
    if not quotes:
        return render(request, "quote.html", {"quote": None})
    weight_quotes = []
    for q in quotes:
        weight_quotes.extend([q]*q.weight)
    quote = random.choice(weight_quotes)
    
    quote.views += 1
    quote.save(update_fields=["views"])
    return render(request, "quote.html", {"quote": quote})

def like_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    liked_quotes = request.session.get("liked_quotes", [])
    if quote_id not in liked_quotes:
        quote.likes += 1
        quote.save(update_fields=["likes"])
        liked_quotes.append(quote_id)
        request.session["liked_quotes"] = liked_quotes
    return redirect("random_quote")

def dislike_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    liked_quotes = request.session.get("liked_quotes", [])
    if quote_id not in liked_quotes:
        quote.dislikes += 1
        quote.save(update_fields=["dislikes"])
        liked_quotes.append(quote_id)
        request.session["liked_quotes"] = liked_quotes
    return redirect("random_quote")

def add_quote(request):
    if request.method == "POST":
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("random_quote")
    else:
        form = QuoteForm()
    return render(request, "add_quote.html", {"form": form})