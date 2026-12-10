values = [-1000, -600, 0, 40, 300, 1200]


def apply_window(value: float, center: float = 40, width: float = 400) -> float:
    lower_limit = center - width / 2
    upper_limit = center + width / 2
    return max(lower_limit, min(value, upper_limit))

def summarize(values: list[float]) -> tuple[float, float, float]:
    return min(values), max(values), sum(values) / len(values)

def add_scan(scan, history = None):
    if history is None:
        history=[]
    history.append(scan)
    return history



def main(values):
    #for value in values:
        #print(f"Soft tissue {value} -> {apply_window(value)}")

    #for value in values:
        #print(f"Lung {value} -> {apply_window(value, center=-600, width=1500)}")

    #lo, hi, avg = summarize(values)
    #print(f"min: {lo}, max: {hi}, mean: {avg}")

    print(add_scan("CT_001"))
    print(add_scan("CT_002"))
    
if __name__ == "__main__":
    main(values)