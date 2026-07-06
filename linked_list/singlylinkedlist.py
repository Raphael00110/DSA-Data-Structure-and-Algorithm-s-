class Node:
    # Assiging value and the nextnode
    def __init__(self, value):
        self.value = value
        self.next_node = None
    # Initializes an empty list where the starting pointer (head) points to nothing (None)
class LinkedList:
    def __init__(self):
        self.head = None


    # Create a new node, point the new node's next link to the current head node, and then update the head label to be this new node
    def prepend(self, value):
    
            new_node = Node(value)
            new_node.next_node = self.head
            self.head = new_node


    '''
     Firstly we create an independent node and then checking to see if head has None value if so 
     the independent node becomes the head else we make the termporate variable equal to the head
     and loop through until we reach tail when the loop breaks the next is None
     so the independent variable is assigned at the end of tail
    '''
    def append(self,value):
    
            new_node = Node(value)
            
            if self.head is None:
                 self.head = new_node
            else:
                 current = self.head

                 while current.next_node is not None:
                      current = current.next_node
                 current.next_node = new_node


# get target loop through all the list if target found True else continue if no target found return False
    def search(self, target):
         current = self.head
         while current:
              if target == current.value:
                   return True
              else:
                   current = current.next_node
         return False
    # if theres no value then return if the value is the head is made None so nothing is pointing to the target
    # make current equal to head and loop through all the list untill you find the target
    # if target found on the next node of the current node then make the next node equal to the next of its next node else continue searching
    def delete (self, target):
         
         if self.head is None:
              return
         if self.head.value == target:
              self.head = self.head.next_node
              return
         current = self.head
         while current.next_node is not None:
              if current.next_node.value == target:
                   current.next_node = current.next_node.next_node
                   return
              else:
                   current = current.next_node
            
         
        










    #firstly current is equal to head then we loop through current incrementing current by the nextnode if its none it terminates
    def transverse(self):
        current = self.head
        while current:
            print(current.value, " -> ", end="")

            current = current.next_node 
        print("None")
