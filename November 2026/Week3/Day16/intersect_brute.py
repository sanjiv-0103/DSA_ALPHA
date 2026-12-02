def intersect(headA,headB):
    currA=headA
    while currA:
        currB=headB
        while currB:
            if currA==currB:
                return currA
            currB=currB.next
        currA=currA.next
    return None