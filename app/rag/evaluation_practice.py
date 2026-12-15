actual = {2,3,4}
retrieved = {2,3,5}
TP = len(actual & retrieved)
FP = len(retrieved-actual )
FN = len(actual - retrieved)
print("TP:",TP)
print("FP:",FP)
print("FN:",FN)
precision = TP / (TP + FP)
recall = TP/(TP + FN)
f1_score = 2*((precision*recall)/(precision+recall))
print("Precision:",precision)
print("recall:",recall)
print("f1-score:",f1_score)
