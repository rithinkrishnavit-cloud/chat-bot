from django.shortcuts import render

from .services import generate_ai_response


def chatbot_view(request):
    answer = ""
    question = ""
    error = ""

    if request.method == "POST":
        question = request.POST.get("prompt", "").strip()

        if not question:
            error = "Please enter a question."
        elif len(question) > 4000:
            error = "Please keep your question under 4000 characters."
        else:
            try:
                answer = generate_ai_response(question)
            except Exception as e:
                # Testing only: shows the real error in the terminal.
                print("GEMINI ERROR:", repr(e))
                error = (
                    "Sorry, the AI service could not process "
                    "your request. Please try again."
                )

    context = {
        "question": question,
        "answer": answer,
        "error": error,
    }

    return render(request, "chatbot.html", context)
