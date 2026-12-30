def reverse(word,ch):
    st=[]
    for i,c in enumerate(word):
        st.append(c)
        if c==ch:
            res=[]
            while st:
                res.append(st.pop())
            return "".join(res)+word[i+1:]
    return word