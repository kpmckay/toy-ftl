#!/bin/python3

# Simple toy FTL to explore write amplification and create training visualizations

import sys
import argparse
import time
import random

class block:

    def __init__(self, pages_per_block):
        self.pages = [None] * pages_per_block 
        self.page_pointer = 0
        self.valid_count  = 0
        self.sealed = 0
        self.pages_per_block = pages_per_block

    def write(self, data):
        if self.sealed == 0:
            self.pages[self.page_pointer] = data
            self.page_pointer += 1
            self.valid_count += 1
            if (self.page_pointer == self.pages_per_block):
                self.sealed = 1
            return (self.page_pointer - 1) 
        else:
            return None

    def read(self, page):
        return self.pages[page] 

    def invalidate(self, page):
        if self.pages[page] is not None:
            self.pages[page] = None
            self.valid_count -= 1
    
    def erase(self):
        self.pages = [None] * self.pages_per_block
        self.page_pointer = 0
        self.valid_count = 0
        self.sealed = 0


class media:

    def __init__(self, user_block_count, op_block_count, pages_per_block):

        self.plane = []
        for _ in range(user_block_count + op_block_count):
            self.plane.append(block(pages_per_block))

        self.l2p = []
        for _ in range(user_block_count * pages_per_block):
            self.l2p.append((None,None))   # block, page

        self.open_block = 0
        self.reserved_block = 1
        self.block_count = user_block_count + op_block_count 
        self.pages_per_block = pages_per_block

    def reverse_read(self, block, page):
        return self.plane[block].read(page)

    def write(self, address):

        map_page = None
        pages_moved_by_gc = 0

        # If this is overwrite, invlaidate the old data
        old_block, old_page = self.l2p[address]
        if old_block is not None:
            if old_page is not None:
                self.plane[old_block].invalidate(old_page)
       
        # We will write the current open block unless it's filled (sealed)
        if self.plane[self.open_block].sealed == 1:

            block_to_gc = None
            min_valid_count = self.pages_per_block

            # Find easiest to GC block (lowest valid count)
            # Start search from current open block to avoid hot spotting
            for b in range(self.open_block, self.block_count):
                if b == self.reserved_block:
                    continue
                if self.plane[b].valid_count < min_valid_count:
                    min_valid_count = self.plane[b].valid_count
                    block_to_gc = b
            for b in range(0, self.open_block):
                if b == self.reserved_block:
                    continue
                if self.plane[b].valid_count < min_valid_count:
                    min_valid_count = self.plane[b].valid_count
                    block_to_gc = b

            # Copy data from GC block to the current reserved block
            for p in range(self.pages_per_block):
                stored_address = self.plane[block_to_gc].read(p)   # Map address is stored in the page
                if stored_address is not None:   # If there is a map address, we need to move the data and update the map 
                    self.plane[block_to_gc].invalidate(p)
                    reloc_page = self.plane[self.reserved_block].write(stored_address)
                    self.l2p[stored_address] = self.reserved_block, reloc_page
                    pages_moved_by_gc += 1

            self.plane[block_to_gc].erase()    # Erase the GC block
            self.open_block = self.reserved_block    # Set the open block to the reserved block (it must have room by virtue of OP)
            self.reserved_block = block_to_gc    # The GC'ed block becomes the next reserved block
       
        # May or may not have a new open block, but it is now correct
        map_page = self.plane[self.open_block].write(address)    # Write the new page, storing the map address
        self.l2p[address] = self.open_block, map_page    # Update the L2P map

        return pages_moved_by_gc


def main():

    parser = argparse.ArgumentParser(description="Toy FTL simulator for write amplification measurements")
    parser.add_argument("blocks", type=int, help="Number of user blocks")
    parser.add_argument("op_blocks", type=int, help="Number of over-provisioned blocks")
    parser.add_argument("pages_per_block", type=int, help="Pages per block")
    parser.add_argument("sim_type", type=int, help="Simulation type, 0 = random, 1 = sequential")
    parser.add_argument("sim_time", type=int, help="Simulation duration in seconds")
    args = parser.parse_args()

    host_address_range = args.blocks * args.pages_per_block
    my_media = media(args.blocks, args.op_blocks, args.pages_per_block)
    
    loop_time = time.time()
    host_pages = 0
    gc_pages = 0
    host_pages_prev = 0
    gc_pages_prev = 0
    address = 0

    while args.sim_time:

        if args.sim_type:    # Sequential 
            address = address + 1
            if address == host_address_range:
                address = 0
        else:    # Random
            address = random.randint(0, host_address_range - 1)

        gc_pages += my_media.write(address)
        host_pages += 1

#       print(f"\nMap state after write")
#       for b in range (blocks + op_blocks):
#           print(f"Block {b}")
#           for p in range (pages_per_block):
#               addy = my_media.reverse_read(b, p)
#               print(f"Page {p} [ {addy} ]")

        if ( time.time() - loop_time > 1 ):
            args.sim_time -= 1
            loop_time = time.time()

            delta_host = host_pages - host_pages_prev
            delta_gc = gc_pages - gc_pages_prev
            print(f"Interval host writes: {delta_host}, Induced internal writes {delta_gc}, WA = {(delta_host+delta_gc)/delta_host:0.2f}")
            host_pages_prev = host_pages
            gc_pages_prev = gc_pages


if __name__ == "__main__":
    main()
