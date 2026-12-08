def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    l=len(scores)
    ans=0
    sum=0
    for i in range(l):
        sum+=weights[i]
    for i in range(l):
        ans+=scores[i]*weights[i]/sum

    return ans
