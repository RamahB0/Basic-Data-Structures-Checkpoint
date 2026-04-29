# Contact Search System Using Data Structures
# This program implements a contact management system using:
# - Doubly Linked List for storing contacts (forward/backward traversal)
# - Hash Table (dictionary) for quick name lookup
# - Naive string matching for substring search


class Contact:
      """Represents a contact with a name and phone number."""
      def __init__(self, name, phone):
                self.name = name
                self.phone = phone


class Node:
      """Node for the doubly linked list."""
      def __init__(self, contact):
                self.contact = contact
                self.prev = None
                self.next = None


class DoublyLinkedList:
      """Doubly linked list to store contacts for forward/backward traversal."""
      def __init__(self):
                self.head = None
                self.tail = None

      def add(self, contact):
                """Add a contact to the end of the list."""
                new_node = Node(contact)
                if self.tail is None:
                              self.head = new_node
                              self.tail = new_node
else:
            new_node.prev = self.tail
              self.tail.next = new_node
            self.tail = new_node

    def display_forward(self):
              """Display all contacts from head to tail."""
              current = self.head
              if current is None:
                            print("No contacts found.")
                            return
                        print("Contacts (Forward):")
        while current:
                      print(f"  {current.contact.name} - {current.contact.phone}")
                      current = current.next

    def display_backward(self):
              """Display all contacts from tail to head."""
        current = self.tail
        if current is None:
                      print("No contacts found.")
                      return
                  print("Contacts (Backward):")
        while current:
                      print(f"  {current.contact.name} - {current.contact.phone}")
                      current = current.prev


class ContactSearchSystem:
      """
          Contact management system combining:
              - Doubly Linked List for ordered storage
                  - Hash Table for O(1) name lookup
                      - Naive string matching for keyword search
                          """
    def __init__(self):
              self.linked_list = DoublyLinkedList()
        self.hash_table = {}  # Python dict as hash table: name -> Contact

    def add_contact(self, name, phone):
              """Add a new contact to the system."""
        if name in self.hash_table:
                      print(f"Contact '{name}' already exists.")
                      return
                  contact = Contact(name, phone)
        self.linked_list.add(contact)
        self.hash_table[name] = contact
        print("Contact added.")

    def search_by_keyword(self, keyword):
              """Search contacts using naive substring matching."""
        found = False
        current = self.linked_list.head
        while current:
                      name = current.contact.name
                      # Naive substring search
                      n = len(name)
                      m = len(keyword)
                      for i in range(n - m + 1):
                                        if name[i:i + m].lower() == keyword.lower():
                                                              print(f"Match found: {current.contact.name} - {current.contact.phone}")
                                                              found = True
                                                              break
                                                      current = current.next
                                if not found:
                                              print("No match found.")

    def search_by_name(self, name):
              """Search contact by exact name using hash table (O(1) lookup)."""
        if name in self.hash_table:
                      contact = self.hash_table[name]
            print(f"Found: {contact.name} - {contact.phone}")
else:
            print(f"Contact '{name}' not found.")

    def view_all_forward(self):
              """Display all contacts in forward order."""
        self.linked_list.display_forward()

    def view_all_backward(self):
              """Display all contacts in backward order."""
        self.linked_list.display_backward()

    def run(self):
              """Main menu loop."""
        while True:
                      print("\n1. Add Contact")
            print("2. Search by Keyword")
            print("3. Search by Exact Name")
            print("4. View All (Forward)")
            print("5. View All (Backward)")
            print("6. Exit")

            choice = input("Enter option: ").strip()

            if choice == "1":
                              name = input("Name: ").strip()
                              phone = input("Phone: ").strip()
                              self.add_contact(name, phone)
elif choice == "2":
                keyword = input("Search keyword: ").strip()
                self.search_by_keyword(keyword)
elif choice == "3":
                name = input("Enter exact name: ").strip()
                self.search_by_name(name)
elif choice == "4":
                self.view_all_forward()
elif choice == "5":
                self.view_all_backward()
elif choice == "6":
                print("Goodbye!")
                break
else:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
      system = ContactSearchSystem()
    system.run()
