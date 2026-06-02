##Solve 'Reverse Linked List', 'Merge Two Sorted Lists', 'Product of Array Except Self'. Draw pointer movements
def reverseList(head):
    prev = None
    curr = head
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev


def mergeTwoLists(l1,l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next

def productExceptSelf(nums):
    res = [1] * len(nums)
    prefix = 1
    for i in range(len(nums)):
        res[i] = prefix
        prefix *= nums[i]
    postfix = 1
    for i in range(len(nums)-1, -1, -1):
        res[i] *= postfix
        postfix *= nums[i]
    return res

head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
result = reverseList(head)
while result:
    print(result.val, end=" → ")
    result = result.next

l1 = ListNode(1, ListNode(3, ListNode(5)))
l2 = ListNode(2, ListNode(4, ListNode(6)))
result = mergeTwoLists(l1, l2)
while result:
    print(result.val, end=" → ")
    result = result.next

print(productExceptSelf([1, 2, 3, 4])) 
print(productExceptSelf([2, 3, 4, 5]))