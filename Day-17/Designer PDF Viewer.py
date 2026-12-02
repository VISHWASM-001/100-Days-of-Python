def designerPdfViewer(h, word):
    heights = {}

    for index, value in enumerate(h):
        heights[chr(97 + index)] = value

    max_height = max(heights[i] for i in word)

    return max_height * len(word)