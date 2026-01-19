from django.shortcuts import render
from .models import NewsEnglish,NewsHindi,MCQ,OneWordQuestion
from django.http import JsonResponse

# Create your views here.

def news_list(request):
    lang = request.GET.get("lang", "en")

    if lang == "hi":
        news = NewsHindi.objects.all()
    else:
        news = NewsEnglish.objects.all()

    return render(request,"news/news_list.html", {"news": news,"lang": lang})

def mcq_practice(request):
    prid = request.GET.get("prid")
    lang = request.GET.get("lang", "en")

    qs = MCQ.objects.filter(news_prid=prid, language=lang)

    questions = []
    for q in qs:
        questions.append({
            "id": q.id,
            "question": q.question,
            "options": {
                "A": q.option_a,
                "B": q.option_b,
                "C": q.option_c,
                "D": q.option_d,
            },
            "correct_option": q.correct_option,
            "explanation": q.explanation,
        })

    return JsonResponse({"questions": questions})


def one_word_practice(request):
    prid = request.GET.get("prid")
    lang = request.GET.get("lang", "en")

    qs = OneWordQuestion.objects.filter(news_prid=prid, language=lang)

    questions = []
    for q in qs:
        questions.append({
            "id": q.id,
            "question": q.question,
            "answer": q.correct_answer,
        })

    return JsonResponse({"questions": questions})
