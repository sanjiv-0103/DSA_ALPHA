def deci(head):
    count=0
    curr=head
    while curr:
        count+=1
        curr=curr.next
    tot=0
    curr=head
    while curr:
        power=1
        for i in range(count-1):
            power*=2
        tot+=curr.val*power
        count-=1
        curr=curr.next
    return tot