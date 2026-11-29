class LinkedList {
    Node head;
    Node tail;
    class Node {
        int val;
        Node next;
        public Node(int val) {
            this.val = val;
            this.next = null;
        }
        public Node(int val, Node next) {
            this.val = val;
            this.next = next;
        }
    }
    public LinkedList() {
        this.head = null;
    }

    public int get(int index) {
        Node curr = head;
        int i = 0;
        while (curr != null && i < index) {
            curr = curr.next;
            i++;
        }
        if (curr == null) {
            return -1;
        }

        return curr.val;
    }

    public void insertHead(int val) {
        if (head == null) {
            head = new Node(val);
            tail = head;
        } else {
            Node node = new Node(val);
            node.next = head;
            head = node;
        }
    }

    public void insertTail(int val) {
        if (head == null) {
            head = new Node(val);
            tail = head;
        } else {
            Node node = new Node(val);
            tail.next = node;
            tail = node;
        }
    }

    public boolean remove(int index) {
        if (head == null) {
            return false;
        }
        if (index == 0) {
            head = head.next;
            return true;
        }
        Node curr = head;
        Node prev = null;
        int i = 0;
        while (curr != null && i < index) {
            prev = curr;
            curr = curr.next;
            i++;
        }
        if (curr == null) {
            return false;
        }
        if (curr == tail) {
            tail = prev;
        }
        prev.next = curr.next;

        return true;
    }

    public ArrayList<Integer> getValues() {
        ArrayList<Integer> res = new ArrayList<>();
        Node curr = head;
        while (curr != null) {
            res.add(curr.val);
            curr = curr.next;
        }
        return res;
    }
}
