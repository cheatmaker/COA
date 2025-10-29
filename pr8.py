# EXP 8 — Cache Mapping Policies (Clean & Readable Version)
import math

def bit_calculations():
    cache_size = 16 * 1024          # 16 KB cache
    mem_size = 4 * 1024 * 1024      # 4 MB main memory
    line_size = 8                   # 8 bytes per cache line
    address_bits = 22               # 22-bit address bus

    cache_lines = cache_size // line_size
    mem_blocks = mem_size // line_size

    offset_bits = int(math.log2(line_size))

    # Direct mapping
    index_bits_direct = int(math.log2(cache_lines))
    tag_bits_direct = address_bits - (index_bits_direct + offset_bits)

    # Fully associative mapping
    index_bits_assoc = 0
    tag_bits_assoc = address_bits - offset_bits

    # 2-way set associative mapping
    set_size = 2
    num_sets = cache_lines // set_size
    index_bits_set = int(math.log2(num_sets))
    tag_bits_set = address_bits - (index_bits_set + offset_bits)

    print("\nCache and Memory Parameters:")
    print(f"Cache Size       : {cache_size} bytes ({cache_size//1024} KB)")
    print(f"Main Memory Size : {mem_size} bytes ({mem_size//1024//1024} MB)")
    print(f"Line Size        : {line_size} bytes")
    print(f"Cache Lines      : {cache_lines}")
    print(f"Memory Blocks    : {mem_blocks}")
    print(f"Address Bits     : {address_bits}\n")

    print(f"{'Mapping Type':<25}{'Tag bits':<12}{'Index bits':<12}{'Offset bits':<12}")
    print("-" * 65)
    print(f"{'Direct Mapping':<25}{tag_bits_direct:<12}{index_bits_direct:<12}{offset_bits:<12}")
    print(f"{'Associative Mapping':<25}{tag_bits_assoc:<12}{index_bits_assoc:<12}{offset_bits:<12}")
    print(f"{'2-Way Set Associative':<25}{tag_bits_set:<12}{index_bits_set:<12}{offset_bits:<12}")

if __name__ == "__main__":
    bit_calculations()
