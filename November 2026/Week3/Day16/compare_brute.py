def compare(headA,headB):
    if not headA and not headB:
        return 0
    if not headA:
        return -1
    if not headB:
        return 1
    if headA.val>headB.val:
        return 1
    if headA.val<headB.val:
        return -1
    return compare(headA.next,headB.next)
