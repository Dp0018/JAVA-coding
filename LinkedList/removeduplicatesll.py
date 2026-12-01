class Solution:

    def deleteDuplicates(self, head):

        current = head

        while current and current.next:

            if current.val == current.next.val:

                current.next = current.next.next

            else:

                current = current.next

        return head
    //Time Complexity: O(n) - where n is the number of nodes in the linked list. We traverse the list once.
    //Space Complexity: O(1) - We are using only a constant amount of extra space