
from ddgs import DDGS
import re


def search_web(query, max_results=3):
    try:
        with DDGS(timeout=15) as ddgs:
            results = ddgs.text(
                query,
                region="in-en",
                safesearch="moderate",
                max_results=max_results,
                backend="auto"
            )

        search_results = []

        for result in results:
            search_results.append({
                "title": result.get("title", "No title"),
                "body": result.get("body", "No description"),
                "url": result.get("href", "")
            })

        return search_results

    except Exception as error:
        print("Web search error:", error)
        return []


def format_search_results(results):
    if not results:
        return "Sorry, I couldn't find online information."

    response = "Here is what I found online:\n\n"

    for index, result in enumerate(results[:3], start=1):
        response += f"{index}. {result['title']}\n"
        response += f"{result['body']}\n"
        response += f"Source: {result['url']}\n\n"

    return response


def get_spoken_answer(results):
    if not results:
        return "Sorry, I couldn't find a reliable answer."

    for result in results:
        text = result.get("body", "").strip()

        if not text:
            continue

        # Remove URLs
        text = re.sub(r'https?://\S+|www\.\S+', '', text)

        # Remove common website references
        text = re.sub(
            r'\b(wikipedia|britannica|source:)\b',
            '',
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(r'\s+', ' ', text).strip()

        sentences = re.split(r'(?<=[.!?])\s+', text)
        answer = " ".join(sentences[:2])

        if len(answer) > 250:
            answer = answer[:247].rsplit(" ", 1)[0] + "..."

        if answer:
            return answer

    return "Sorry, I couldn't find a useful answer."
