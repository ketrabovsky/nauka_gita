
def srednia(x):
    return sum(x)/len(x)

def wazona(x, w):
    ws = sum(w)
    return sum( x1 * y1 for x1, y1 in zip(x, w))/ws
