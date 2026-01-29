def recommend(show_category):
    print("Hi👋, We have Included:" ,   "Thriller,",
                          "Comedy,",
                          "Real Incident")
    
    data = {
        "movies": ["Horror:" "Kishkindapuri", "Dies Irae", "Demonte Colony" 
                  "Comedy:" "Home Alone", "The Hangover", "Housemets"  "|" 
                  "Reality:" "The Pursuit of Happyness","The Social Network","Hacksaw Ridge"],
        "books": ["Harry Potter", "Atomic Habits", "Rich Dad Poor Dad"],
        "music": ["U1 shanker", "Anirudh", "Aadhi"],

        
    }


    if show_category in data:
        return data[show_category]
    else:
        return "Oops! This recommendation is not Available. Can you try another? Like movies/books/music!"

yourchoice = input("Enter , What you choose to watch? (movies/books/music): ")
print("Recommended:", recommend(yourchoice))
