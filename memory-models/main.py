def main() -> None:
    # Memory is a place where a computer can store data.
    # Most general purpose memory for general purpose computing is
    # specifically RAM (random access memory), and it's usually
    # volatile (data is lost when power is lost).

    # Side note: Random access (AKA direct access) is a property of
    # a data structure that means you can access a piece of data
    # in the data structure very quickly, regardless of its location
    # in the data structure.

    # You can think of RAM as a gigantic list / array of bytes.

    # The way it works is via memory addresses. Because RAM is basically
    # an array of bytes, each byte has an index. An index of a byte in RAM
    # is referred to as a memory address. The way the computer accesses
    # the Nth byte in some structure is by doing memory address arithmetic
    # by adding offsets to base addresses, then sending the computed address
    # off to the RAM to request the byte at that location.

    # Examples of things stored in RAM include:
    # 1. Functions / code
    # 2. Global variables / contants
    # 3. Local variables / constants
    x = 5

    # Basically, data dynamically created by programs, for programs, gets
    # stored in RAM. If you want something to be stored on disk,
    # you usually have to "opt in" to that (File I/O)
    
    # The advantage of RAM over the disk is primarily speed.

    # Given that RAM is basically just a big array of bytes,
    # the question remains: how should all of your program's data
    # be ORGANIZED into the RAM?

    # There are two main memory models that address this question:
    # 1. The Stack
    # 2. The Heap

    # In Python, the programmer generally doesn't get to decide whether
    # something gets stored on the stack vs the heap. The interpreter
    # decides that for you.

    # The Stack is very carefully organized and structured. It is
    # a stack, which is a LIFO abstract data type. You can imagine the
    # stack like a stack of plates. If you want to add a plate to the stack,
    # you put it on top. If you want to remove a plate from the stack, you
    # remove it from the top. i.e., a plate removed is always the last plate
    # that was added. Because of this requirement, the stack is pretty
    # much always guauranteed to be contiguous (not fragmented). Packed
    # tightly together. Because the stack is neatly organized,
    # your computer can add new variables to the stack very quickly. It can
    # also remove variables from the stack very quickly. It can also access
    # variables on the stack (esp. within the current stack frame) very
    # quickly.

    # However, the stack's LIFO constraint can get in the way.
    # Suppose you want a list in your program that can grow over time.
    my_list = [1, 5, 4, 3, 8, 9, 1, 2, 4, 1]

    y = 'hello'
    
    my_list.append(7)

    # If the list is stored on the stack, this might be quite difficult.
    # Generally, in order to resize something, you often have to move it,
    # at least if that something has a contiguity requirement.
    # By definition, to move an object in memory means to create a copy of
    # it elsewhere, and then to "delete" the original copy of it.

    # The stack's LIFO constraint prevents deleting things at arbitrary times.
    
    # The Heap is another place in memory where a program can store data.
    # The Heap basically has no nice structure to it. You can delete stuff
    # from the heap in whatever order you'd like. The heap is less constrainted,
    # but arbitrary deletions can lead to fragmentation / wasted memory.
    # The computer has to deal with this. These problems slow things down.
    # The computer has to run complicated algorithms to decide where to store
    # data in the heap. This slows down allocations.


if __name__ == '__main__':
    main()
