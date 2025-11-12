import sys

def find_min_in_degree(filename):
    try:
        with open(filename, 'r') as f:
            # 1. Read 'n' (number of vertices)
            n_line = f.readline()
            if not n_line:
                print("Error: File is empty.", file=sys.stderr)
                return
            
            n = int(n_line.strip())

            # 2. Initialize in-degrees list
            in_degrees = [0] * n

            # 3. Read edges and compute in-degrees
            for line in f:
                line = line.strip()
                if not line: # Skip blank lines
                    continue
                    
                parts = line.split()
                s, t = map(int, parts)
                
                # 4. Update in-degree for target vertex
                if t < n: # Basic check to ensure target is in range
                    in_degrees[t] += 1
                else:
                    print(f"Warning: Edge target {t} is out of range (n={n}).", file=sys.stderr)
        
        # 5. Find minimal in-degree
        if not in_degrees:
            print("Graph has no vertices.")
            return

        min_degree = min(in_degrees)
        print(f"Minimal in-degree is: {min_degree}")

        # 6. Find all vertices with the minimal in-degree
        print("Vertices with minimal in-degree:")
        found_vertices = []
        for vertex, degree in enumerate(in_degrees):
            if degree == min_degree:
                found_vertices.append(str(vertex))
        
        # Print all found vertices on one line for clarity
        print(" ".join(found_vertices))


    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.", file=sys.stderr)
    except ValueError:
        print("Error: File format is incorrect. Check for non-integer values.", file=sys.stderr)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Print usage instructions to standard error
        print("Usage: python3 your_script_name.py <graph_file.txt>", file=sys.stderr)
        sys.exit(1) # Exit with a non-zero status to indicate an error

    graph_filename = sys.argv[1]
    find_min_in_degree(graph_filename)