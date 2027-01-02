class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Example used in the comments: 1 → 2 → 3 → 4 → 5, n = 2 (remove 4)

        # Put an extra node in front of the list: 0 → 1 → 2 → 3 → 4 → 5
        # Now every real node, even the first, has a node before it.
        before_head = ListNode(0, head)

        # Two "fingers", both starting on the extra 0 node.
        node_before_target = before_head   # will stop just before the node to remove
        lead_node = before_head            # will find the end of the list

        # Move only the lead finger n steps, to make a gap of n.
        # Example: lead_node goes 0 → 1 → 2
        for _ in range(n):
            lead_node = lead_node.next

        # Move both fingers together, so the gap stays n.
        # Stop when lead_node is on the last node (nothing after it).
        # Example: lead_node ends on 5, node_before_target ends on 3
        while lead_node.next:
            node_before_target = node_before_target.next
            lead_node = lead_node.next

        # Only fingers have moved so far. This line changes the list:
        # make 3 point to 5 instead of 4.
        #   node_before_target.next       is 4 (the node to remove)
        #   node_before_target.next.next  is 5 (the node after it)
        node_before_target.next = node_before_target.next.next

        # The list is now 0 → 1 → 2 → 3 → 5.
        # Return what comes after the extra 0: 1 → 2 → 3 → 5
        return before_head.next