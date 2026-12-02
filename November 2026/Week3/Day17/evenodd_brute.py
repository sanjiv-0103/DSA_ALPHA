def evenodd(head):
    def split(node):
        if not node:
            return None,None,None,None
        evenH,evenT,oddH,oddT=split(node.next)
        node.next=None
        if node.val%2==0:
            node.next=evenH
            return node,evenT if evenT else node,oddH,oddT
        node.next=oddH
        return evenH,evenT,node,oddT if oddT else node
    evenH,evenT,oddH,oddT=split(head)
    if evenT:
        evenT.next=oddH
        return evenH
    return oddH