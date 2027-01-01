class f:
    def merge(self,w1,w2):
        w3=""
        for i in range(min(len(w1),len(w2))):
            w3+=w1[i]
            w3+=w2[i]
        w3+=w1[min(len(w1),len(w2)):]
        w3+=w2[min(len(w1),len(w2)):]
        return w3
F=f()
print(F.merge("absa","jsd"))
   