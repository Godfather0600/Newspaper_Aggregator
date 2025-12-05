from newspaper import Article

def summarize_article(url):
    news_article = Article(url)
    news_article.download()
    news_article.parse()

    import nltk
    nltk.download("punkt")
    news_article.nlp()

    print("Author :"+ str(news_article.authors))

    date = news_article.publish_date
    print("Publish Date:" + str(date.strftime("%B %d, %Y")))

    print("Top Image:" + str(news_article.top_image))

    image_string = "All Images"
    for image in news_article.images:
        image_string += "\n\t" + image
    print(image_string)

    print("A Quick Article Summary: -------------------------------")

    print(news_article.summary)
summarize_article("https://www.thehindu.com/sci-tech/health/could-unregulated-use-of-alternative-medicines-be-causing-kidney-disease-in-telangana/article70348025.ece")
