# Propozycja implementacji word_count
# for word in text.split():
#     counts[word] = counts.get(word, 0) + 1


# Propozycja implementacji top_n_words
# def custom_sort(item):
#     return (-item[1], item[0])


# sorted_items = sorted(
#     counts.items(),
#     key=custom_sort
# )


def word_count(text):
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    
    return counts


def top_n_words(counts, n): 
    if n <= 0:
        return []

    sorted_items = sorted(
        counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    return sorted_items[:n]
